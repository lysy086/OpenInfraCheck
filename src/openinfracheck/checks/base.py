from dataclasses import asdict, dataclass
from typing import Any


@dataclass
class CheckResult:
    check_id: str
    title: str
    status: str
    summary: str
    details: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
