import re

# Common SQL Injection Patterns
SQL_PATTERNS = [
    r"(\bor\b|\band\b).*=.*",
    r"(--)",
    r"(;)",
    r"(/\*)",
    r"(\*/)",
    r"(union\s+select)",
    r"(drop\s+table)",
    r"(delete\s+from)",
    r"(insert\s+into)",
    r"(update\s+.+set)",
    r"(select\s+\*)",
    r"(xp_)",
    r"(exec)",
    r"(information_schema)",
    r"(sleep\s*\()",
]


def detect_sql_injection(text):

    if not text:
        return False

    text = text.lower()

    for pattern in SQL_PATTERNS:
        if re.search(pattern, text):
            return True

    return False