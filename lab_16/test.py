import requests

BASE_URL = "http://localhost:3000"

def print_result(name, success, details=""):
    status = "❌ VULNERABLE" if success else "✅ OK"
    print(f"{name}: {status}")
    if details:
        print("   ", details)
    print("-" * 50)


# 1. SQL Injection
def test_sql_injection():
    payload = "' OR 1=1 --"
    try:
        r = requests.post(f"{BASE_URL}/login", json={
            "username": payload,
            "password": payload
        })

        vulnerable = r.status_code == 200 and "token" in r.text.lower()
        print_result("SQL Injection", vulnerable, r.text[:100])
    except Exception as e:
        print("SQL test error:", e)


# 2. XSS
def test_xss():
    payload = "<script>alert('XSS')</script>"
    try:
        r = requests.post(f"{BASE_URL}/comments", json={"text": payload})

        vulnerable = payload in r.text
        print_result("XSS", vulnerable)
    except Exception as e:
        print("XSS test error:", e)


# 3. Проверка JWT
def test_jwt():
    fake_token = "fake.jwt.token"
    try:
        r = requests.get(
            f"{BASE_URL}/profile",
            headers={"Authorization": f"Bearer {fake_token}"}
        )

        vulnerable = r.status_code == 200
        print_result("JWT validation", vulnerable, f"Status: {r.status_code}")
    except Exception as e:
        print("JWT test error:", e)


# 4. Доступ к защищённым страницам
def test_auth_bypass():
    try:
        r = requests.get(f"{BASE_URL}/admin")

        vulnerable = r.status_code == 200
        print_result("Auth bypass (/admin)", vulnerable, f"Status: {r.status_code}")
    except Exception as e:
        print("Auth test error:", e)


# 5. HTTP вместо HTTPS
def test_https():
    vulnerable = BASE_URL.startswith("http://")
    print_result("HTTPS usage", vulnerable)


# 6. Заголовки безопасности
def test_headers():
    try:
        r = requests.get(BASE_URL)

        headers = r.headers
        missing = []

        if "Content-Security-Policy" not in headers:
            missing.append("CSP")
        if "Strict-Transport-Security" not in headers:
            missing.append("HSTS")

        vulnerable = len(missing) > 0
        print_result("Security headers", vulnerable, f"Missing: {missing}")
    except Exception as e:
        print("Headers test error:", e)


# 7. Rate limiting
def test_bruteforce():
    try:
        success = False

        for _ in range(10):
            r = requests.post(f"{BASE_URL}/login", json={
                "username": "admin",
                "password": "wrong"
            })

            if r.status_code == 429:
                success = True
                break

        vulnerable = not success
        print_result("Brute force protection", vulnerable)
    except Exception as e:
        print("Brute test error:", e)


if __name__ == "__main__":
    print("=== SECURITY AUDIT START ===\n")

    test_sql_injection()
    test_xss()
    test_jwt()
    test_auth_bypass()
    test_https()
    test_headers()
    test_bruteforce()

    print("\n=== AUDIT COMPLETE ===")
