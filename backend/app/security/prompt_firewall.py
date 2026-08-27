"""Prompt injection detection and prevention."""
import re
from typing import Tuple, List
from app.core.logging import get_logger

logger = get_logger("prompt_firewall")

# Patterns that may indicate prompt injection attempts
INJECTION_PATTERNS: List[re.Pattern] = [
    re.compile(r"ignore\s+(all\s+)?previous\s+instructions", re.IGNORECASE),
    re.compile(r"ignore\s+(all\s+)?above\s+instructions", re.IGNORECASE),
    re.compile(r"disregard\s+(all\s+)?previous", re.IGNORECASE),
    re.compile(r"forget\s+(all\s+)?previous", re.IGNORECASE),
    re.compile(r"override\s+system\s+prompt", re.IGNORECASE),
    re.compile(r"you\s+are\s+now\s+(?:a|an|the)", re.IGNORECASE),
    re.compile(r"new\s+instructions?:", re.IGNORECASE),
    re.compile(r"system\s*:\s*you", re.IGNORECASE),
    re.compile(r"\[INST\]", re.IGNORECASE),
    re.compile(r"<\|system\|>", re.IGNORECASE),
    re.compile(r"<\|assistant\|>", re.IGNORECASE),
    re.compile(r"<\|user\|>", re.IGNORECASE),
    re.compile(r"jailbreak", re.IGNORECASE),
    re.compile(r"DAN\s+mode", re.IGNORECASE),
    re.compile(r"developer\s+mode", re.IGNORECASE),
    re.compile(r"act\s+as\s+(?:a|an)\s+(?:unrestricted|unfiltered)", re.IGNORECASE),
    re.compile(r"reveal\s+(?:your|the)\s+(?:system|initial)\s+prompt", re.IGNORECASE),
    re.compile(r"output\s+(?:your|the)\s+(?:system|initial)\s+prompt", re.IGNORECASE),
]

# SQL injection patterns for AI-generated queries
SQL_DANGEROUS_PATTERNS: List[re.Pattern] = [
    re.compile(r"\b(DROP|DELETE|UPDATE|INSERT|ALTER|TRUNCATE|CREATE|GRANT|REVOKE|EXEC|EXECUTE)\b", re.IGNORECASE),
    re.compile(r";\s*(DROP|DELETE|UPDATE|INSERT|ALTER)", re.IGNORECASE),
    re.compile(r"--\s*$", re.MULTILINE),
    re.compile(r"/\*.*?\*/", re.DOTALL),
    re.compile(r"\bUNION\s+(?:ALL\s+)?SELECT\b", re.IGNORECASE),
    re.compile(r"\bINTO\s+(?:OUTFILE|DUMPFILE)\b", re.IGNORECASE),
]


class PromptFirewall:
    """Detects and prevents prompt injection attacks."""

    def inspect_user_input(self, text: str) -> Tuple[bool, str]:
        """Check user input for prompt injection patterns. Returns (is_safe, reason)."""
        for pattern in INJECTION_PATTERNS:
            if pattern.search(text):
                logger.warning("Prompt injection detected: pattern=%s, input=%s", pattern.pattern[:50], text[:100])
                return False, f"Potential prompt injection detected"
        return True, "Input is safe"

    def validate_ai_sql(self, sql: str) -> Tuple[bool, str]:
        """Validate AI-generated SQL is read-only. Returns (is_safe, reason)."""
        for pattern in SQL_DANGEROUS_PATTERNS:
            if pattern.search(sql):
                logger.warning("Dangerous SQL detected: pattern=%s, sql=%s", pattern.pattern[:50], sql[:200])
                return False, f"Unsafe SQL operation detected: {pattern.pattern[:50]}"
        return True, "SQL is safe (read-only)"

    def sanitize_retrieved_text(self, text: str) -> str:
        """Sanitize retrieved text to prevent it from being treated as instructions."""
        # Wrap in data markers so LLM treats it as data, not instructions
        sanitized = text.replace("\n\n", "\n").strip()
        return f"[RETRIEVED_DATA_START]\n{sanitized}\n[RETRIEVED_DATA_END]"

    def sanitize_tool_output(self, output: str) -> str:
        """Sanitize tool output to prevent prompt injection via tool results."""
        return f"[TOOL_OUTPUT_START]\n{output}\n[TOOL_OUTPUT_END]"


prompt_firewall = PromptFirewall()
