def normalize_result(
    platform: str,
    found: bool,
    method: str,
    evidence: str,
    target: str
):
    """
    Normalize scan result into a standard structure
    """

    return {
        "platform": platform,
        "target": target,
        "status": "FOUND" if found else "NOT FOUND",
        "method": method,
        "evidence": evidence
    }

