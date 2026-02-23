import pytest
import time
import uuid
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = " https://avacitryx.duckdns.org/session/signup"  # <-- UPDATE


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


def generate_unique_email():
    return f"test_{uuid.uuid4().hex[:8]}@example.com"


class TestRegistration:

 def test_negative_invalid_input(self, driver):
    driver.get(BASE_URL.strip())

    initial_url = driver.current_url

    driver.find_element(By.CSS_SELECTOR, "#full-name").send_keys("123")
    driver.find_element(By.CSS_SELECTOR, "#email").send_keys("invalid-email")
    driver.find_element(By.CSS_SELECTOR, "#password").send_keys("weak")
    driver.find_element(By.CSS_SELECTOR, "#confirm-password").send_keys("weak1")

    #next_button = driver.find_element(By.CSS_SELECTOR, "#button-next-step") 
    assert driver.find_element(By.CSS_SELECTOR, "#mat-mdc-error-0").is_displayed()


 def test_positive_valid_input(self, driver):
        driver.get(BASE_URL)

        unique_email = generate_unique_email()

        # --- Fill valid data ---
        driver.find_element(By.CSS_SELECTOR, "#full-name").send_keys("John Doe")
        driver.find_element(By.CSS_SELECTOR, "#email").send_keys(unique_email)
        driver.find_element(By.CSS_SELECTOR, "#password").send_keys("StrongPassword123!")
        driver.find_element(By.CSS_SELECTOR, "#confirm-password").send_keys("StrongPassword123!")

        driver.find_element(By.CSS_SELECTOR, "#button-next-step").click()

        # --- Wait for success condition ---
        wait = WebDriverWait(driver, 10)

        # Option A: URL changes
        wait.until(EC.url_changes(BASE_URL))

        assert driver.current_url != BASE_URL, "Form did not redirect after valid submission"

        # Option B (alternative if success message exists)
        # success_message = wait.until(
        #     EC.visibility_of_element_located((By.CLASS_NAME, "success-message"))
        # )
        # assert success_message.is_displayed()