from fastapi.testclient import TestClient
from main import app
import httpx

client = TestClient(app)



def test_login_for_user_success():
    print(f"\ntest_login_for_user_success 테스트 시작\n")
    response_token = client.post("/token", data={"username": "alice", "password": "secret"})
    assert response_token.status_code == 200
    token = response_token.json()["access_token"]
    print(f"response_token: {response_token.json()}")
    
    response_me = client.get("/me",headers={"Authorization":"Bearer "+token})
    assert response_me.status_code == 200
    assert response_me.json()["roles"][0] == "user"
    print(f"response_me: {response_me.json()}")

    response_admin = client.get("/admin",headers={"Authorization":"Bearer "+token})
    assert response_admin.status_code == 403
    print(f"response_admin: {response_admin.json()}")

    print(f"\ntest_login_for_user_success 테스트 종료 \n")


def test_login_for_admin():

    print(f"\ntest_login_for_admin_success 테스트 시작\n")
    response_token = client.post("/token", data={"username": "admin", "password": "admin123"})
    assert response_token.status_code == 200
    token = response_token.json()["access_token"]
    print(f"response_token: {response_token.json()}")
    
    response_me = client.get("/me",headers={"Authorization":"Bearer "+token})
    assert response_me.status_code == 200
    assert len(response_me.json()["roles"]) == 2
    print(f"response_me: {response_me.json()}")

    response_admin = client.get("/admin",headers={"Authorization":"Bearer "+token})
    assert response_admin.status_code == 200
    print(f"response_admin: {response_admin.json()}")
    print(f"\ntest_login_for_admin_success 테스트 종료 \n")

def test_login_failed():
    print(f"\ntest_login_failed 테스트 시작\n")
    response = client.post("/token", data={"username": "alice", "password": "secret_garden"})
    assert response.status_code == 400
    print(f"response: {response.json()}")
    print(f"\ntest_login_failed 테스트 종료 \n")

