import platform
import shutil
import subprocess
from pathlib import Path
from typing import Any

from .base import CheckResult


def _run(command: list[str]) -> str | None:
    if not shutil.which(command[0]):
        return None
    try:
        result = subprocess.run(
            command, capture_output=True, text=True, timeout=5, check=False
        )
        return result.stdout.strip() if result.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def collect_host_info() -> dict[str, Any]:
    info: dict[str, Any] = {
        "hostname": platform.node(),
        "system": platform.system(),
        "release": platform.release(),
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "distribution": None,
        "uptime_seconds": None,
        "cpu_count": None,
        "memory": {},
        "root_filesystem": {},
    }

    os_release = Path("/etc/os-release")
    if os_release.exists():
        values = {}
        for line in os_release.read_text(errors="replace").splitlines():
            if "=" in line and not line.startswith("#"):
                key, value = line.split("=", 1)
                values[key] = value.strip().strip('"')
        info["distribution"] = values.get("PRETTY_NAME")

    try:
        info["uptime_seconds"] = int(float(Path("/proc/uptime").read_text().split()[0]))
    except (OSError, ValueError, IndexError):
        pass

    try:
        info["cpu_count"] = len(
            [line for line in Path("/proc/cpuinfo").read_text().splitlines()
             if line.startswith("processor") and ":" in line]
        ) or None
    except OSError:
        pass

    try:
        mem = {}
        for line in Path("/proc/meminfo").read_text().splitlines():
            key, value = line.split(":", 1)
            if key in {"MemTotal", "MemAvailable", "SwapTotal", "SwapFree"}:
                mem[key] = value.strip()
        info["memory"] = mem
    except (OSError, ValueError):
        pass

    try:
        usage = shutil.disk_usage("/")
        info["root_filesystem"] = {
            "total_bytes": usage.total,
            "used_bytes": usage.used,
            "free_bytes": usage.free,
            "used_percent": round(usage.used / usage.total * 100, 1) if usage.total else None,
        }
    except OSError:
        pass

    return info


def host_check() -> CheckResult:
    details = collect_host_info()
    return CheckResult(
        check_id="host.inventory",
        title="System information",
        status="OK" if details.get("hostname") else "WARN",
        summary="Host inventory collected." if details.get("hostname")
        else "Host identity could not be determined.",
        details=details,
    )
