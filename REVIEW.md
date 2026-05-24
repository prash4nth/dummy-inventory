# Review Instructions

## What "Important" means here
Reserve the Important severity for findings that would:
- Break application behavior (logic errors, wrong types, unhandled None)
- Leak sensitive data (PII in logs, credentials in source)
- Cause security vulnerabilities (SQL injection, path traversal, weak crypto)
- Cause production incidents (unhandled exceptions, race conditions, resource leaks)

Style suggestions, naming conventions, missing docstrings, and refactoring ideas are
Nit at most. They should never be tagged as Important.

## Cap the nits
Report at most 5 Nit-level findings per review. If you found more than 5, mention
the total count in the summary instead of posting them all inline.

## Do not report
- Issues that linters or auto-formatters already enforce (formatting, import order)
- Files inside `tests/` directory (test code intentionally breaks production rules)
- Generated files, lockfiles, or vendored dependencies
- Import ordering or sorting issues

## Always check
- SQL queries use parameterized statements (no f-strings, no string concatenation)
- User input is validated before filesystem access
- Sensitive data (emails, passwords, user IDs) is NOT logged anywhere
- Exceptions are caught specifically, not silently swallowed with bare `except:`
- Database and file operations use context managers (`with` statements)
- No hardcoded credentials or default secrets in source code

## After the first review
After the first review on a PR, suppress new Nit-level findings and only post
Important findings on subsequent pushes.
