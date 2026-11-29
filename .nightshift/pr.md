test(registers): the ICS lists only open violations — V-ENG-008-04, V-ENG-005-02

Add a standard-library test that ensures every violation named in an ICS "Open violations" cell has OPEN status in docs/VIOLATIONS.md. This prevents the register drift addressed by #14 from returning.

Tested:
- `python3 -m unittest discover -s tests` (13 tests passed)
- `npm ci && npm run format:check && npm run lint`
- `ruff check . && ruff format --check .`

Addresses #14.

Session-Id: ses_dd7345179ffeAYezzLEypWl8uL
