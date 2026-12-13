from pathlib import Path
import shutil
import subprocess

from .base import CheckResult


def _read_sshd_setting(path: Path, setting: str) -> str | None:
    if not path.exists():
        return None
    try:
        for line in path.read_text(errors="replace").splitlines():
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                parts = stripped.split(None, 1)
                if len(parts) == 2 and parts[0].lower() == setting.lower():
                    return parts[1].strip().lower()
    except OSError:
        return None
    return None


def security_check() -> CheckResult:
    sshd_config = Path("/etc/ssh/sshd_config")
    password_auth = _read_sshd_setting(sshd_config, "PasswordAuthentication")
    permit_root = _read_sshd_setting(sshd_config, "PermitRootLogin")

    details = {
        "ssh_config_present": sshd_config.exists(),
        "password_authentication": password_auth or "not-explicitly-set",
        "permit_root_login": permit_root or "not-explicitly-set",
        "firewall": "unknown",
    }

    status = "OK"
    notes = []

    if password_auth == "yes":
        status = "WARN"
        notes.append("SSH password authentication is explicitly enabled.")
    if permit_root == "yes":
        status = "WARN"
        notes.append("SSH root login is explicitly enabled.")

    if shutil.which("ufw"):
        try:
            result = subprocess.run(
                ["ufw", "status"], capture_output=True, text=True, timeout=5, check=False
            )
            output = (result.stdout or result.stderr).strip()
            details["firewall"] = output.splitlines()[0] if output else "unknown"
        except (OSError, subprocess.TimeoutExpired):
            details["firewall"] = "check-failed"
    elif shutil.which("firewall-cmd"):
        try:
            result = subprocess.run(
                ["firewall-cmd", "--state"], capture_output=True, text=True, timeout=5, check=False
            )
            details["firewall"] = result.stdout.strip() or "unknown"
        except (OSError, subprocess.TimeoutExpired):
            details["firewall"] = "check-failed"

    return CheckResult(
        check_id="security.baseline",
        title="Basic security posture",
        status=status,
        summary=" ".join(notes) if notes else "No obvious SSH configuration warnings detected.",
        details=details,
    )
