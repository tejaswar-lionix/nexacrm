"""PII detection and sanitization."""
import re
import math
from typing import Dict, List, Tuple


class PIISanitizer:
    """Detects and redacts personally identifiable information."""

    PATTERNS: Dict[str, re.Pattern] = {
        "EMAIL": re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"),
        "PHONE_IN": re.compile(r"\b(?:\+91[\s-]?)?[6-9]\d{9}\b"),
        "PHONE_US": re.compile(r"\b(?:\+?1[-.]?)?\(?[2-9]\d{2}\)?[-.]?\d{3}[-.]?\d{4}\b"),
        "AADHAAR": re.compile(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"),
        "PAN": re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"),
        "SSN": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
        "CREDIT_CARD": re.compile(r"\b(?:\d{4}[-\s]?){3}\d{4}\b"),
        "AWS_KEY": re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{12,24}\b"),
        "API_KEY": re.compile(r"(?i)(api_key|secret_key|password|token)\s*[:=]\s*[\'\"][a-zA-Z0-9_\-+=/]{16,}[\'\"]"),
    }

    def sanitize(self, text: str) -> str:
        """Redact all detected PII from text."""
        result = text
        for pii_type, pattern in self.PATTERNS.items():
            result = pattern.sub(f"[REDACTED_{pii_type}]", result)
        return result

    def detect(self, text: str) -> List[Tuple[str, str, int, int]]:
        """Detect PII in text. Returns list of (type, match, start, end)."""
        detections = []
        for pii_type, pattern in self.PATTERNS.items():
            for match in pattern.finditer(text):
                detections.append((pii_type, match.group(), match.start(), match.end()))
        return detections

    def calculate_entropy(self, data: str) -> float:
        """Calculate Shannon entropy of a string (high entropy may indicate secrets)."""
        if not data:
            return 0.0
        entropy = 0.0
        for char in set(data):
            p = data.count(char) / len(data)
            if p > 0:
                entropy -= p * math.log2(p)
        return entropy

    def is_high_entropy(self, data: str, threshold: float = 4.5) -> bool:
        """Check if string has suspiciously high entropy (potential secret)."""
        return self.calculate_entropy(data) > threshold


pii_sanitizer = PIISanitizer()
