import shutil
import subprocess

from .base import CheckResult


def _command_output(command: list[str]) -> tuple[int, str]:
    if not shutil.which(command[0]):
        return 127, ""
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=5, check=False)
        return result.returncode, result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""


def network_check() -> CheckResult:
    details: dict[str, str | None] = {"default_route": None, "listening_tcp": None}
    route_code, route = _command_output(["ip", "route", "show", "default"])
    details["default_route"] = route if route_code == 0 and route else None

    socket_code, sockets = _command_output(["ss", "-lnt"])
    details["listening_tcp"] = sockets if socket_code == 0 and sockets else None

    available = details["default_route"] is not None or details["listening_tcp"] is not None
    return CheckResult(
        check_id="network.basics",
        title="Basic network diagnostics",
        status="OK" if available else "INFO",
        summary="Network diagnostics collected." if available
        else "Neither ip nor ss output was available; install iproute2 for fuller results.",
        details=details,
    )
