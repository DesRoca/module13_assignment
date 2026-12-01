import uuid

def test_successful_registration(page, fastapi_server):
    base_url = fastapi_server.rstrip("/")

    page.goto(f"{base_url}/register")

    unique_id = uuid.uuid4().hex[:8]

    page.locator("#username").fill(f"testuser_{unique_id}")
    page.locator("#email").fill(f"test_{unique_id}@example.com")
    page.locator("#first_name").fill("Test")
    page.locator("#last_name").fill("User")
    page.locator("#password").fill("SecurePass123!")
    page.locator("#confirm_password").fill("SecurePass123!")

    page.locator('button[type="submit"]').click()

    page.locator("#successMessage").wait_for(state="visible")
    assert "Registration successful" in page.locator("#successMessage").inner_text()

def test_successful_login(page, fastapi_server):
    base_url = fastapi_server.rstrip("/")
    unique_id = uuid.uuid4().hex[:8]

    # Register a user first
    page.goto(f"{base_url}/register")

    username = f"loginuser_{unique_id}"
    password = "SecurePass123!"

    page.locator("#username").fill(username)
    page.locator("#email").fill(f"login_{unique_id}@example.com")
    page.locator("#first_name").fill("Login")
    page.locator("#last_name").fill("User")
    page.locator("#password").fill(password)
    page.locator("#confirm_password").fill(password)

    page.locator('button[type="submit"]').click()
    page.locator("#successAlert").wait_for(state="visible")

    # Log in with the newly registered user
    page.goto(f"{base_url}/login")

    page.locator("#username").fill(username)
    page.locator("#password").fill(password)
    page.locator('button[type="submit"]').click()

    page.wait_for_url("**/dashboard")

    assert page.url.endswith("/dashboard")
    assert page.evaluate("localStorage.getItem('access_token')") is not None

def test_short_password(page, fastapi_server):
    base_url = fastapi_server.rstrip("/")
    unique_id = uuid.uuid4().hex[:8]

    page.goto(f"{base_url}/register")

    page.locator("#username").fill(f"shortuser_{unique_id}")
    page.locator("#email").fill(f"short_{unique_id}@example.com")
    page.locator("#first_name").fill("Short")
    page.locator("#last_name").fill("Password")
    page.locator("#password").fill("Ab1!")
    page.locator("#confirm_password").fill("Ab1!")

    page.locator('button[type="submit"]').click()

    page.locator("#errorAlert").wait_for(state="visible")

    assert "Password must be at least 8 characters long" in page.locator("#errorMessage").inner_text()

def test_wrong_password(page, fastapi_server):
    base_url = fastapi_server.rstrip("/")
    unique_id = uuid.uuid4().hex[:8]

    username = f"wrongpass_{unique_id}"
    password = "SecurePass123!"

    # Register a user first
    page.goto(f"{base_url}/register")

    page.locator("#username").fill(username)
    page.locator("#email").fill(f"wrongpass_{unique_id}@example.com")
    page.locator("#first_name").fill("Wrong")
    page.locator("#last_name").fill("Password")
    page.locator("#password").fill(password)
    page.locator("#confirm_password").fill(password)

    page.locator('button[type="submit"]').click()
    page.locator("#successAlert").wait_for(state="visible")

    # Attempt login with an incorrect password
    page.goto(f"{base_url}/login")

    page.locator("#username").fill(username)
    page.locator("#password").fill("WrongPassword123!")
    page.locator('button[type="submit"]').click()

    page.locator("#errorAlert").wait_for(state="visible")

    assert page.locator("#errorMessage").inner_text().strip()
    assert page.evaluate("localStorage.getItem('access_token')") is None