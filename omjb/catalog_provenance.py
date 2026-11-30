"""Validate provenance metadata without importing tool definitions."""
import re

def validate_source(record):
    """Return validation errors for a metadata-only source record."""
    if not isinstance(record, dict):
        return ["expected object"]
    errors = []
    allowed = {"profile", "sha256", "provenance", "authenticity"}
    if set(record) != allowed:
        errors.append("unexpected or missing metadata fields")
    if record.get("profile") not in ("Sol", "Astra"):
        errors.append("unsupported profile")
    digest = record.get("sha256")
    if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
        errors.append("invalid SHA-256")
    if record.get("provenance") != "user-supplied":
        errors.append("unsupported provenance")
    if record.get("authenticity") != "unverified":
        errors.append("authenticity must remain unverified")
    return errors
