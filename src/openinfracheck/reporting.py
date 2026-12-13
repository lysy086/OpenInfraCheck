import json
from datetime import datetime, timezone
from typing import Any


def build_report(results: list[dict[str, Any]]) -> dict[str, Any]:
    counts = {key: sum(1 for item in results if item["status"] == key)
              for key in ("OK", "WARN", "INFO", "ERROR")}
    return {
        "tool": "OpenInfraCheck",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "summary": {"total": len(results), **counts},
        "checks": results,
    }


def render_json(report: dict[str, Any]) -> str:
    return json.dumps(report, indent=2, ensure_ascii=False)


def render_markdown(report: dict[str, Any]) -> str:
    summary = report["summary"]
    lines = [
        "# OpenInfraCheck audit report",
        "",
        f"- Generated: `{report['generated_at']}`",
        f"- Checks: **{summary['total']}**",
        f"- OK: {summary['OK']} | WARN: {summary['WARN']} | "
        f"INFO: {summary['INFO']} | ERROR: {summary['ERROR']}",
        "",
        "## Results",
        "",
    ]
    for item in report["checks"]:
        lines.extend([
            f"### [{item['status']}] {item['title']}",
            "",
            item["summary"],
            "",
            "```json",
            json.dumps(item["details"], indent=2, ensure_ascii=False),
            "```",
            "",
        ])
    return "\n".join(lines)
