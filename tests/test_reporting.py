from openinfracheck.reporting import build_report, render_json, render_markdown


def test_report_summary_counts():
    report = build_report([
        {"check_id": "a", "title": "A", "status": "OK", "summary": "fine", "details": {}},
        {"check_id": "b", "title": "B", "status": "WARN", "summary": "review", "details": {}},
    ])
    assert report["summary"]["total"] == 2
    assert report["summary"]["OK"] == 1
    assert report["summary"]["WARN"] == 1


def test_renderers_include_check_title():
    report = build_report([
        {"check_id": "host.inventory", "title": "System information",
         "status": "OK", "summary": "Collected", "details": {}}
    ])
    assert "System information" in render_json(report)
    assert "System information" in render_markdown(report)
