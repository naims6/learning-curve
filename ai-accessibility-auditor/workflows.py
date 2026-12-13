from model import model
from scanner import scan_website
from schemas import AuditReport, IssueAnalysis


def analyze_one_issue(issue: dict):
    structured_model = model.with_structured_output(IssueAnalysis, method="json_schema")

    return structured_model.invoke(f"""
        Analyze this accessibility finding.

        Finding:
        {issue}

        Explain the problem and suggest
        a practical fix.

        Return the issue ID from the input.
        """)


def analyze_findings(findings: list):
    analyses = []

    for issue in findings:
        result = analyze_one_issue(issue)

        analyses.append(result)

    return analyses


def create_report(url: str, analyses: list):
    critical_count = sum(1 for item in analyses if item.severity == "critical")

    reports_model = model.with_structured_output(AuditReport, method="json_schema")

    return reports_model.invoke(f"""
        Create a concise accessibility audit report.

        Website: {url}

        Findings:
        {[item.model_dump() for item in analyses]}

        Total issues: {len(analyses)}
        Critical issues: {critical_count}

        Include practical recommendations.
        """)


def run_audit(url: str):
    # step 1: Scan

    scan_result = scan_website(url)

    if not scan_result["success"]:
        raise RuntimeError("Website scan failed")

    findings = scan_result["findings"]

    # step 2 Analyze
    analyses = analyze_findings(findings)

    # Step 3: Generate report
    report = create_report(url, analyses)

    # Step 4: Decide next action
    needs_review = any(item.severity == "critical" for item in analyses)

    return {"report": report, "needs_human_review": needs_review}
