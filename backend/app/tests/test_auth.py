from app.core.security import hash_password
from app.models.user import Role, User
from app.tests.conftest import TestSession

PW = "Passw0rd!xyz"


def make_user(email, role, password=PW):
    with TestSession() as db:
        db.add(User(email=email, full_name="Test User", password_hash=hash_password(password), role=role))
        db.commit()


def login(client, email, password=PW):
    return client.post("/api/v1/auth/login", data={"username": email, "password": password})


def auth_header(client, email):
    token = login(client, email).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


def test_register_creates_citizen_without_exposing_password(client):
    r = client.post("/api/v1/auth/register", json={"email": "a@x.com", "full_name": "Asha K", "password": PW})
    assert r.status_code == 201
    body = r.json()
    assert body["role"] == "citizen"
    assert "password" not in body and "password_hash" not in body


def test_register_cannot_choose_role(client):
    r = client.post(
        "/api/v1/auth/register",
        json={"email": "b@x.com", "full_name": "Bob B", "password": PW, "role": "authority"},
    )
    assert r.status_code == 201
    assert r.json()["role"] == "citizen"


def test_duplicate_email_rejected(client):
    payload = {"email": "c@x.com", "full_name": "Chitra", "password": PW}
    assert client.post("/api/v1/auth/register", json=payload).status_code == 201
    assert client.post("/api/v1/auth/register", json=payload).status_code == 409


def test_short_password_rejected(client):
    r = client.post("/api/v1/auth/register", json={"email": "d@x.com", "full_name": "Dev D", "password": "short"})
    assert r.status_code == 422


def test_login_success_and_wrong_password(client):
    make_user("e@x.com", Role.citizen)
    assert login(client, "e@x.com").status_code == 200
    assert login(client, "e@x.com", "wrong-password").status_code == 401


def test_me_requires_token(client):
    assert client.get("/api/v1/auth/me").status_code == 401
    make_user("f@x.com", Role.citizen)
    r = client.get("/api/v1/auth/me", headers=auth_header(client, "f@x.com"))
    assert r.status_code == 200
    assert r.json()["email"] == "f@x.com"


def test_citizen_cannot_create_users(client):
    make_user("g@x.com", Role.citizen)
    r = client.post(
        "/api/v1/users",
        json={"email": "t@x.com", "full_name": "Team One", "password": PW, "role": "response_team"},
        headers=auth_header(client, "g@x.com"),
    )
    assert r.status_code == 403


def test_authority_can_create_response_team_user(client):
    make_user("boss@x.com", Role.authority)
    r = client.post(
        "/api/v1/users",
        json={"email": "t@x.com", "full_name": "Team One", "password": PW, "role": "response_team"},
        headers=auth_header(client, "boss@x.com"),
    )
    assert r.status_code == 201
    assert r.json()["role"] == "response_team"