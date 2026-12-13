# Contributing

Thanks for considering a contribution to OpenInfraCheck.

## Development setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Before opening a pull request

- Keep checks read-only unless a separately reviewed feature explicitly requires otherwise.
- Add tests for new behavior.
- Do not include real hostnames, IP addresses, credentials, or production reports in fixtures.
- Run `pytest` and `ruff check .`.
- Document platform limitations and permission requirements.

Please discuss major features in an issue before starting implementation.
