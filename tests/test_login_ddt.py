import pytest
import os
from pages.login_page import LoginPage
from utils.data_reader import get_login_data

DATA_FILE = "test_data/login_data.csv"

def take_screenshot(driver, name):
    os.makedirs("screenshots", exist_ok=True)
    driver.save_screenshot(f"screenshots/{name}.png")


@pytest.mark.parametrize("data", get_login_data(DATA_FILE))
def test_login_ddt(driver, data):

    username = data["username"]
    password = data["password"]
    expected = data["expected"]

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)

    try:
        if expected == "valid":
            assert login_page.is_login_successful()
            print(f" PASS: {username}")

        else:
            assert "Username and password" in login_page.get_error_message()
            print(f" PASS (Invalid handled): {username}")

    except Exception:
        take_screenshot(driver, f"failure_{username}")
        print(f" FAIL: {username}")
        raise