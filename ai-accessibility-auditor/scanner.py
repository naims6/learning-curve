def scan_website(url: str) -> dict:

    # Fake findings for learning.

    return {
        "success": True,
        "url": url,
        "findings": [
            {"id": 101, "element": "img", "issue": "Missing alt attribute"},
            {"id": 102, "element": "button", "issue": "Insufficient color contrast"},
            {"id": 103, "element": "input", "issue": "Missing accessible label"},
        ],
    }
