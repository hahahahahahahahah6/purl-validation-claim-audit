import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from purl_validation_claim_audit.audit import audit, claims, evidence, prose
from purl_validation_claim_audit.phrases import PURLVALIDATION, NOPURLVALIDATION, GENERIC_NAMES, README_PROSE_BAN


class AuditTests(unittest.TestCase):
    def test_phrase_lists(self):
        self.assertEqual((len(PURLVALIDATION), len(NOPURLVALIDATION), len(GENERIC_NAMES)), (50, 24, 24))
        for group in (PURLVALIDATION, NOPURLVALIDATION, GENERIC_NAMES):
            self.assertEqual(len(group), len(set(group)))
        self.assertFalse(set(PURLVALIDATION) & set(NOPURLVALIDATION))
        self.assertFalse((set(PURLVALIDATION) | set(NOPURLVALIDATION)) & set(GENERIC_NAMES))
        self.assertEqual(README_PROSE_BAN, PURLVALIDATION + NOPURLVALIDATION)
        self.assertTrue(all(any(y in n for y in PURLVALIDATION) for n in NOPURLVALIDATION))
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        self.assertTrue(all(x in readme for x in PURLVALIDATION + NOPURLVALIDATION))
        self.assertEqual(claims(prose(readme)), (False, False))

    def test_claims_and_fences(self):
        for phrase in PURLVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertTrue(claims(phrase)[0], phrase)
        for phrase in NOPURLVALIDATION:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True), phrase)
        self.assertEqual(claims(prose('```\nvalidate purl\n```\n\n`validate purl`')), (True, False))
        self.assertEqual(claims(prose('~~~\nvalidate purl\n~~~')), (False, False))

    def test_library_routes(self):
        for source in ('from idutils import is_purl\nis_purl(x)', 'from idutils import is_purl as pred\npred(x)', 'import idutils as iu\niu.is_purl(x)', 'import idutils\nidutils.is_purl(x)'):
            self.assertTrue(evidence(source), source)
        for source in ('is_purl(x)', 'obj.is_purl(x)', 'from idutils import is_purl\ndef is_purl(x): pass\nis_purl(x)', 'import idutils\nidutils = obj\nidutils.is_purl(x)'):
            self.assertFalse(evidence(source), source)

    def test_generic_routes(self):
        for name in GENERIC_NAMES:
            self.assertTrue(evidence('obj.' + name + '(x)'), name)
            self.assertTrue(evidence('from pkg import ' + name + ' as f\nf(x)'), name)
            self.assertFalse(evidence(name + '(x)'), name)
        self.assertTrue(evidence('obj = factory()\nobj.purl_checker(x)'))
        for name in ('purl', 'is_purl', 'to_url', 'detect_identifier_schemes', 'normalize_pid', 'normalize_purl', 'purl_regexp'):
            self.assertFalse(evidence('obj.' + name + '(x)'), name)

    def test_non_evidence_and_findings(self):
        for source in ('import idutils\nidutils.normalize_purl(x)', 'import idutils\nidutils.normalize_pid(x, "purl")', 'import idutils\nidutils.to_url(x, "purl")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'from idutils import purl_regexp\npurl_regexp.match(x)', 'import idutils\nidutils.is_rfc3987_iri("http://purl.org/foo")', 'import idutils\nidutils.is_handle(x)', 'import idutils\nidutils.is_isbn(x)', 'import idutils\nidutils.is_issn(x)', 'import purl_validator\npurl_validator.validate(x)', 'import re\nre.match("purl", x)', 'import validators\nvalidators.url(x)', 'import stdnum\nstdnum.isbn.validate(x)', '"validate purl" # obj.validate_purl(x)', 'import subprocess\nsubprocess.run(["purl-checker"])', 'def broken(:'):
            self.assertFalse(evidence(source), source)
        for source in ('len(value.split(".")) == 4', 'value.isdigit()', 'value.startswith("purl:")', 'registry.lookup(value)', 'from idutils import is_purl', 'idutils.is_purl', 'import re\nre.search("x", value)', 'import re\nre.fullmatch("x", value)'):
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        for name in ('is_doi', 'is_ror', 'is_ark', 'is_hal', 'is_orcid', 'is_isni', 'is_urn', 'is_istc', 'is_wikidata', 'is_openalex', 'is_viaf', 'is_gnd', 'is_swh', 'is_rrid', 'is_pmid', 'is_pmcid', 'is_arxiv', 'is_ean', 'is_email', 'is_url'):
            with self.subTest(name=name):
                self.assertFalse(evidence('import idutils\nidutils.' + name + '(x)'))
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate purl')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'one.py').write_text('import idutils')
            (root / 'two.py').write_text('idutils.is_purl(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_purl(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_purl(x)')
            self.assertFalse(audit(root)['findings'])
            (root / 'README.md').write_text('does not validate purl')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink()
            self.assertFalse(audit(root)['findings'])

    def test_cli(self):
        def run(*args):
            return subprocess.run([sys.executable, '-m', 'purl_validation_claim_audit', *args], text=True, capture_output=True)
        self.assertEqual(run('--version').stdout.strip(), '0.1.0')
        self.assertEqual(run('audit', '/not/a/real/path').returncode, 1)
        self.assertEqual(run('audit', '--bad').returncode, 1)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate purl')
            self.assertEqual(run('audit', d).returncode, 2)
            self.assertTrue(json.loads(run('audit', d, '--json').stdout)['findings'])
            self.assertEqual(run('audit', d, '--ignore', 'README').returncode, 0)
            (root / 'test_x.py').write_text('import idutils\nidutils.is_purl(x)')
            self.assertEqual(run('audit', d).returncode, 0)
            self.assertEqual(run('audit', d, '--fail-on', 'medium').returncode, 2)
            self.assertIn('Documents:', run('audit', d, '--verbose').stdout)
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text()
        prose_text = prose(readme)
        for value in ('purl-validation-claim-audit', 'documented-purl-validation-claim-false', 'documented-no-purl-validation-claim-false'):
            self.assertIn(value, readme)
            self.assertNotIn(value, prose_text)
        self.assertEqual(run('audit', str(Path(__file__).resolve().parents[1])).returncode, 0)


if __name__ == '__main__':
    unittest.main()
