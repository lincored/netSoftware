from flask import Flask, request, jsonify, make_response
from functools import wraps
import time

app = Flask(__name__)

VALID_USERNAME = "admin"
VALID_PASSWORD = "admin123"
VALID_TOKEN = "valid.jwt.token"

login_attempts = {}
RATE_WINDOW = 60
MAX_ATTEMPTS = 5

comments = []


def client_ip():
    return request.headers.get("X-Forwarded-For", request.remote_addr or "127.0.0.1")


@app.after_request
def add_security_headers(resp):
    resp.headers["Content-Security-Policy"] = "default-src 'self'"
    resp.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["X-Frame-Options"] = "DENY"
    return resp


def rate_limit_login():
    ip = client_ip()
    now = time.time()
    attempts = login_attempts.get(ip, [])
    attempts = [ts for ts in attempts if now - ts < RATE_WINDOW]
    if len(attempts) >= MAX_ATTEMPTS:
        login_attempts[ip] = attempts
        return False
    attempts.append(now)
    login_attempts[ip] = attempts
    return True


def require_auth(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth = request.headers.get("Authorization", "")
        if not auth.startswith("Bearer "):
            return jsonify({"error": "unauthorized"}), 401
        token = auth.removeprefix("Bearer ").strip()
        if token != VALID_TOKEN:
            return jsonify({"error": "unauthorized"}), 401
        return f(*args, **kwargs)
    return wrapper


@app.route("/", methods=["GET"])
def index():
    return jsonify({"status": "ok"})


@app.route("/login", methods=["POST"])
def login():
    if not rate_limit_login():
        return jsonify({"error": "too many requests"}), 429

    data = request.get_json(silent=True) or {}
    username = data.get("username", "")
    password = data.get("password", "")

    if username == VALID_USERNAME and password == VALID_PASSWORD:
        return jsonify({"token": VALID_TOKEN}), 200

    return jsonify({"error": "invalid credentials"}), 401


@app.route("/comments", methods=["POST", "GET"])
def comments_route():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        text = data.get("text", "")
        comments.append(text)
        return jsonify({"ok": True, "text": text}), 200
    return jsonify({"comments": comments})


@app.route("/profile", methods=["GET"])
@require_auth
def profile():
    return jsonify({"user": VALID_USERNAME, "role": "user"}), 200


@app.route("/admin", methods=["GET"])
@require_auth
def admin():
    return jsonify({"admin": True}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=False)