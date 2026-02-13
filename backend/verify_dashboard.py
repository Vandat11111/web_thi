import requests

BASE_URL = "http://127.0.0.1:8000/api"


def test_auth_flow():
    # 1. Register Admin
    print("1. Registering Admin...")
    reg_data = {"username": "admin", "password": "password123"}
    try:
        resp = requests.post(f"{BASE_URL}/auth/register-admin", json=reg_data)
        if resp.status_code == 201:
            print("   Admin registered successfully.")
        elif resp.status_code == 400 and "already registered" in resp.text:
            print("   Admin already exists.")
        else:
            print(
                f"   Failed to register admin: {resp.status_code} {resp.text}")
            return
    except Exception as e:
        print(f"   Error connecting: {e}")
        return

    # 2. Login
    print("\n2. Logging in...")
    login_data = {"username": "admin", "password": "password123"}
    resp = requests.post(f"{BASE_URL}/auth/login", data=login_data)
    if resp.status_code != 200:
        print(f"   Login failed: {resp.status_code} {resp.text}")
        return

    token = resp.json()["access_token"]
    print(f"   Login successful. Token: {token[:20]}...")

    # 3. Access Dashboard (Students)
    print("\n3. Fetching Students (Protected)...")
    headers = {"Authorization": f"Bearer {token}"}
    resp = requests.get(f"{BASE_URL}/dashboard/students", headers=headers)
    if resp.status_code == 200:
        print(f"   Success! Found {len(resp.json())} students.")
        print(f"   Data: {resp.json()}")
    else:
        print(f"   Failed to fetch students: {resp.status_code} {resp.text}")

    # 4. Access Questions
    print("\n4. Fetching Questions (Protected)...")
    resp = requests.get(f"{BASE_URL}/dashboard/questions", headers=headers)
    if resp.status_code == 200:
        print(f"   Success! Found {len(resp.json())} questions.")
    else:
        print(f"   Failed to fetch questions: {resp.status_code} {resp.text}")


test_auth_flow()
