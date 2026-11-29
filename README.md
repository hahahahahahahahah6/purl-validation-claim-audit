# Persistent URL claim audit

An offline audit of documented persistent-URL claims against Python source.

## Usage

```sh
purl-validation-claim-audit audit . --json
python3 -m purl_validation_claim_audit audit .
```

The default threshold is high; use `--fail-on medium`, repeat `--ignore PREFIX`, or add `--verbose` for details. Exit status is 0 for a pass, 2 for findings at the threshold, and 1 for usage or input errors.

## Findings

```
documented-purl-validation-claim-false
documented-no-purl-validation-claim-false
```

A positive claim without production evidence is high severity, or medium when evidence appears only in tests. A negative claim contradicted by production evidence is high severity. Source is inspected statically; fenced documentation is excluded.

## Matched phrases

```
validate purl
validates purl
validating purl
purl validation
purl validations
purl validator
purl validation check
purl check
check purl
verify purl
purl verification
purl is valid
purl is invalid
valid purl
invalid purl
purl validity
purl format validation
validate purl format
purl length validation
purl character validation
is valid purl
is purl valid
purl validation library
purl validation function
purl validation tool
checks purl
checking purl
verifies purl
verifying purl
validate persistent uniform resource locator
validates persistent uniform resource locator
validating persistent uniform resource locator
persistent uniform resource locator validation
persistent uniform resource locator validations
persistent uniform resource locator validator
persistent uniform resource locator validation check
persistent uniform resource locator check
check persistent uniform resource locator
verify persistent uniform resource locator
persistent uniform resource locator verification
persistent uniform resource locator is valid
persistent uniform resource locator is invalid
valid persistent uniform resource locator
invalid persistent uniform resource locator
persistent uniform resource locator validity
persistent uniform resource locator format validation
validate persistent uniform resource locator format
is valid persistent uniform resource locator
is persistent uniform resource locator valid
persistent uniform resource locator validation library
no purl validation
does not validate purl
no purl validator
no purl validation check
does not support purl validation
without purl validation
purl validation not supported
purl validation not available
cannot validate purl
cannot check purl
does not check purl
no purl check
does not verify purl
no purl verification
purl validation not implemented
does not validate purl format
no persistent uniform resource locator validation
does not validate persistent uniform resource locator
no persistent uniform resource locator validator
persistent uniform resource locator validation not supported
cannot validate persistent uniform resource locator
does not verify persistent uniform resource locator
no persistent uniform resource locator verification
persistent uniform resource locator validation not implemented
```

```
purl
persistent uniform resource locator
purl.org
http
identifier
resolver
path
scheme
```

## Limitations

A conversion call returns the input unchanged and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct parse is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

An ISBN call judges a book number string and is not recognised.

An ISSN call judges a serial number string and is not recognised.

An ARK call judges an archival resource key string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so any non-empty path passes the shape check.

The scheme check is case-insensitive: HTTP://purl.org/foo is accepted.

The host check is case-sensitive: http://PURL.ORG/foo is rejected.

A one-character path passes the shape check: http://purl.org/a is accepted.

A sub-domain is rejected: http://sub.purl.org/foo is rejected.

An empty path fails the shape check: http://purl.org is rejected.

A scheme-relative form fails the shape check: //purl.org/foo is rejected.

A query string passes the shape check: http://purl.org/foo?x=1 is accepted.

A leading space passes the shape check.

A trailing space passes the shape check.

A trailing newline passes the shape check.

A non-ASCII character passes the shape check.

A bad percent escape passes the shape check: http://purl.org/foo%zz is accepted.

A non-resolver host is rejected: http://example.org/foo is rejected.

An empty string fails the shape check.

A conversion call never judges: to_url returns the input unchanged for a PURL.

A normalizing call never judges: normalize_pid returns garbage unchanged for garbage input.

A detection call on a PURL returns purl and url.

A detection call on a plain URL returns url only.

A detection call on a UniProt PURL returns url only.

A detection call on garbage returns nothing.

An integer input raises an error instead of judging.

A None input is rejected without judging.

A bytes input is rejected without judging.

A URL call accepts a PURL and is not recognised.

A Handle call accepts a PURL and is not recognised.

An IRI call accepts a PURL and is not recognised.

The predicate returns a boolean, not a match object.

The judgement is never whether a record exists.

The host list is fixed: only five resolver hosts are accepted.

A userinfo in the address fails the shape check: http://user@purl.org/foo is rejected.

A port in the address fails the shape check: http://purl.org:8080/foo is rejected.

The UniProt resolver host is rejected: http://purl.uniprot.org/uniprot/P12345 is rejected.

A Package URL is a different identifier: pkg:npm/foo@1.0.0 is rejected.

A Package URL validator validates Package URLs, not Persistent URLs.

```
validate purl
```

The bare phrase above can describe a manual runbook step.

```
purl validation
```

The bare phrase above can describe a roadmap feature.

```
purl validator
```

The bare phrase above can describe a hosted web page.

```
purl check
```

The bare phrase above can describe a field-presence lint rule.

```
check purl
```

The bare phrase above can describe a manual runbook step.

```
verify purl
```

The bare phrase above can describe a visual account confirmation.

```
purl validation check
```

The bare phrase above can describe a field-presence check.

```
valid purl
```

The bare phrase above can appear as example output.

```
purl is valid
```

The bare phrase above can appear as example error text.

```
purl is invalid
```

The bare phrase above can name a configuration flag or column.

```
purl validity
```

The bare phrase above can describe a format without code.

```
purl format validation
```

The bare phrase above can describe a shape-only check.

```
validate purl format
```

The bare phrase above can name a specification section.

```
validate persistent uniform resource locator
```

The bare phrase above can describe a manual runbook step.

```
persistent uniform resource locator validation
```

The bare phrase above can describe a manual runbook step.

```
check persistent uniform resource locator
```

The bare phrase above can describe a manual runbook step.

```
verify persistent uniform resource locator
```

The bare phrase above can name a specification section.

```
persistent uniform resource locator check
```

The bare phrase above can name a reference-data checklist item.

```
persistent uniform resource locator validation check
```

The bare phrase above can describe a result from an external platform.

```
persistent uniform resource locator validator
```

The bare phrase above alone names a string without judging it.

```
purl
```

The bare phrase above alone does not claim a judgement.

```
persistent uniform resource locator
```

The bare phrase above alone does not claim a judgement.

```
purl.org
```

The bare phrase above alone does not claim a judgement.

```
http
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
resolver
```

The bare phrase above alone does not claim a judgement.

```
path
```

The bare phrase above alone does not claim a judgement.

```
scheme
```

The bare phrase above alone does not claim a judgement.

## Differentiation

Fetching a PURL record over the network (the record-lookup family).

Reading a PURL out of text or a document (the extraction family).

Resolving a PURL into a URL (the resolution family).

Turning a PURL into a landing-page address (the conversion family).

Checking whether a string is a well-formed digital object identifier string (the doi family).

Checking whether a string is a well-formed handle-system string (the handle family).

Checking whether a string is a well-formed archival resource key (the ark family).

Checking whether a string is a well-formed preprint identifier string (the arxiv family).

Checking whether a string is a well-formed bare decimal integer string (the pmid family).

Checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

Checking whether a string is a well-formed researcher identifier string (the orcid family).

Checking whether a serial number passes the ISSN check digit (the issn family).

Checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family).

Checking whether a URL is well-formed (the url family).

Checking whether a string is a well-formed ror string (the ror family).

Checking whether a string is a well-formed virtual authority file identifier string (the viaf family).

Checking whether a string is a well-formed wikidata identifier string (the wikidata family).

Checking whether a string is a well-formed integrated authority file identifier string (the gnd family).

Checking whether a string is a well-formed software-heritage string (the swh family).

Checking whether a string is a well-formed openalex identifier string (the openalex family).

Checking whether a string is a well-formed name identifier string (the isni family).

Checking whether a library identifier string is well-formed (the isil family).

Checking whether a string is a well-formed text-content string (the istc family).

Checking whether a string is a well-formed science-resource string (the cstr family).

Checking whether a string is a well-formed research-resource string (the rrid family).

Checking whether a string is a well-formed uniform resource name string (the urn family).

Checking whether a string is a well-formed package url string (the package-url family).

Checking whether a barcode number string is well-formed (the ean family).

Checking whether a barcode number string is well-formed (the gtin family).

Checking whether a card number is well-formed (the credit-card family).

Checking whether an email address is well-formed (the email family).

Checking whether a phone number is well-formed (the phone family).

Checking whether a universally unique identifier string is well-formed (the uuid family).

Checking whether a string is a well-formed six-letter classification string (the cfi family).

Checking whether a creditor-reference string is well-formed (the creditor-reference family).

Reading a classification string out of a document (the classification-code-extraction family).

Looking a string up by its classification code (the classification-code-lookup family).

Assigning a new classification code to a string (the classification-code-assignment family).

Checking whether a string is a well-formed hal identifier string (the hal family).

Checking whether input is checked at all (the generic validation family).

Checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

Checking whether a version string is a well-formed semantic version (the semver-validation family).

Checking whether a hardware address string is well-formed (the MAC-address-validation family).

Checking whether a business identifier code string is well-formed (the BIC-validation family).

Checking whether a cron-expression string is well-formed (the cron-expression-validation family).

Turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

Checking whether anything runs on a schedule (the scheduled-execution family).

Checking whether a date string is well-formed (the date-validation family).

Checking whether a call times out (the timeout family).

Checking whether a payment is processed (the payment-processing family).

Reading a card number out of a document (the credit-card-extraction family).

Checking whether a user is authenticated (the auth family).

Hashing a password (the password-hashing family).

Generating a password (the password-generation family).

Encrypting a PDF (the PDF-encryption family).

Sending an email (the email-sending family).

Sending a text message (the SMS-sending family).

Reading data out of a document (the document-extraction family).

Scanning a barcode (the barcode-scanning family).

Checking whether a password is strong (the password-strength family).

Checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

Checking whether a domain name is well-formed (the domain-validation family).

Checking whether an IP address is well-formed (the IP-validation family).

Parsing JSON (the JSON-parsing family).

Matching a regular expression (the regex family).

Parsing a URL (the URL-parsing family).

Fetching a URL (the URL-fetching family).

Resolving a domain name (the DNS family).

Generating a barcode (the barcode-generation family).

Reading an account number out of a document (the account-extraction family).

Reading a vehicle identification number out of a document (the VIN-extraction family).

Decoding a vehicle identification number (the VIN-decoding family).

Looking up a vehicle identification number's history (the VIN-history-lookup family).

Checking whether a hex color string is well-formed (the hex-color-validation family).

Checking whether a chemical registry number string is well-formed (the CASRN-validation family).

Checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

Checking whether a securities identifier string is well-formed (the ISIN-validation family).

Looking up a securities identifier's record (the ISIN-record-query family).

Reading a securities identifier out of a document (the ISIN-extraction family).

Checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a PURL).

Checking whether a device identifier string is well-formed (the IMEI-validation family).

Checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

Checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

Checking whether a music number string is well-formed (the ISMN-validation family).

Checking whether an audiovisual number string is well-formed (the ISAN-validation family).

Checking whether a release identifier string is well-formed (the GRid-validation family).

Checking whether a serial number string is well-formed (the generic-serial-number family).

Checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

Looking up a financial instrument identifier's record (the FIGI-record-query family).

Reading a financial instrument identifier out of a document (the FIGI-extraction family).

Checking whether a recording code string is well-formed (the ISRC-validation family).

Checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

Checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

Checking whether a Tron address string is well-formed (the Tron-address-validation family).

Checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

Checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

Checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

Checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

Checking whether a private key string is well-formed (the private-key-validation family).

Looking up a balance or transactions on a block explorer (the block-explorer family).

Generating an address (the address-generation family).

Reading an address out of a document (the address-extraction family).

Confirming receipt of a payment (the payment-receipt family).

Reading a spreadsheet (the spreadsheet-reading family).

Generating a spreadsheet (the spreadsheet-generation family).

Reading a Word document (the Word-reading family).

Generating a Word document (the Word-generation family).

Reading a presentation (the presentation-reading family).

Generating a presentation (the presentation-generation family).

Extracting text from a PDF (the PDF-extraction family).

Generating a PDF (the PDF-generation family).

Merging PDFs (the PDF-merging family).

Splitting a PDF (the PDF-splitting family).

Rotating a PDF (the PDF-rotation family).

Filling a PDF form (the PDF-form-filling family).

Watermarking a PDF (the PDF-watermarking family).

Redacting a PDF (the PDF-redaction family).

Compressing a PDF (the PDF-compression family).

Annotating a PDF (the PDF-annotation family).

Checking whether a container number string is well-formed (the container-number-validation family).

Checking whether a ship number string is well-formed (the IMO-validation family).

Checking whether a subscriber identity string is well-formed (the IMSI-validation family).

Checking whether a tax identifier string is well-formed (the VATIN-validation family).

Checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

Checking whether a classification string is well-formed (the classification-validation family).

Checking whether a six-character classification string is well-formed (the CFI-validation family).
