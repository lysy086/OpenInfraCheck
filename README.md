# OpenInfraCheck

**OpenInfraCheck** is an open-source, read-only infrastructure diagnostics toolkit for Linux environments. It collects basic host, network, service, and security-posture information and produces human-readable JSON or Markdown reports.

> Status: early development / MVP. Checks are intentionally conservative and do not modify system configuration.

## Features

- Linux host inventory: OS, kernel, uptime, CPU, memory, disk usage.
- Security posture checks: SSH configuration indicators, firewall tooling/status, pending package updates (best effort).
- Network diagnostics: hostname resolution, default route, listening TCP sockets (best effort).
- Service checks for common infrastructure components.
- JSON and Markdown report output.
- Read-only by default; no automatic remediation.

## Requirements

- Python 3.10+
- Linux (Debian/Ubuntu are the primary tested targets)
- Optional system utilities: `ip`, `ss`, `systemctl`, `apt`

The tool can run without root privileges. Some checks may return `unknown` when the current user lacks permission.

## Install from source

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/OpenInfraCheck.git
cd OpenInfraCheck
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -e .
```

## Usage

Run a full audit:

```bash
openinfracheck audit
```

Write a JSON report:

```bash
openinfracheck audit --format json --output report.json
```

Write a Markdown report:

```bash
openinfracheck audit --format markdown --output report.md
```

Show available checks:

```bash
openinfracheck checks
```

## Example output

```text
OpenInfraCheck — infrastructure audit
Host: example-host
Platform: Debian GNU/Linux
Checks: 8 | OK: 5 | WARN: 2 | INFO: 1 | ERROR: 0

[OK] System information collected
[WARN] SSH password authentication appears enabled
[INFO] Firewall status could not be determined
```

The exact results depend on the host and available system utilities.

## Security and privacy

OpenInfraCheck is designed to be read-only. It does not change firewall rules, SSH settings, services, packages, or network configuration.

Reports may contain sensitive infrastructure details, including hostnames, IP addresses, usernames, installed software, and service names. Review reports before sharing them publicly.

Please do not commit real audit reports, secrets, private keys, tokens, or production configuration to this repository.

## Project structure

```text
src/openinfracheck/
├── checks/
│   ├── host.py
│   ├── network.py
│   └── security.py
├── reporting.py
└── cli.py
tests/
.github/workflows/
```

## Roadmap

- [x] Initial Linux audit CLI
- [x] JSON and Markdown reports
- [x] Basic automated tests
- [ ] Debian/Ubuntu package inventory
- [ ] Proxmox VE read-only API integration
- [ ] Mail server DNS checks (SPF, DKIM, DMARC, PTR)
- [ ] Zabbix integration
- [ ] HTML report template
- [ ] Plugin interface for custom checks
- [ ] Signed release artifacts

## Contributing

Contributions are welcome. Please open an issue before making large changes.

1. Fork the repository.
2. Create a feature branch.
3. Add or update tests.
4. Run `pytest`.
5. Open a pull request with a clear description.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
