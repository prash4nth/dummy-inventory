# Inventory Service - Project Conventions

## Python Standards
- Python 3.10+ with full type hints on all public functions
- snake_case for functions and variables, PascalCase for classes
- Use `pathlib` for file paths, not `os.path`
- Use context managers (`with` statements) for all file and database operations
- Google-style docstrings on all public functions
- Max line length: 100 characters

## Error Handling
- Never use bare `except:` — always catch specific exception types
- Do not silently swallow exceptions; always log with traceback
- Custom exceptions must inherit from `InventoryError` base class

## Security
- Never hardcode credentials, secrets, or API keys
- All SQL queries must use parameterized statements (never f-strings or %-formatting)
- Never log PII: emails, user IDs, passwords, or full request bodies
- Validate and sanitize all user inputs before filesystem access

## Testing
- Use pytest for all tests
- New features require test coverage in `tests/`
- Mock external dependencies (database, HTTP clients, file I/O)
