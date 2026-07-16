from security.sql_detector import detect_sql_injection

tests = [
    "saro",
    "' OR 1=1 --",
    "DROP TABLE users;",
    "admin",
    "UNION SELECT * FROM users"
]

for t in tests:
    print(t, "->", detect_sql_injection(t))