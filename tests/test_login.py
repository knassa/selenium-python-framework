import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.po_login import Login
from utils.test_data import TestConfig


@pytest.mark.smoke
def test_demo_user_can_log_in(browser):
    login = Login(browser, TestConfig.USERNAME, TestConfig.PASSWORD)
    login.enter_username()
    login.enter_password()
    login.click_login()

    dashboard_heading = WebDriverWait(browser, 15).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "h6"))
    )
    assert dashboard_heading.text == "Dashboard"
