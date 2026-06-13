JWT_SECRET = "auth-service-hardcoded-jwt-secret"
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "password123"


def check_admin(username, password):
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        return True
    return False


def build_session_cookie(response):
    response.set_cookie("admin_session", "static-session-token")
    return response

