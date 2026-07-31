import pytest

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import generate_email, generate_password
from locators import RegistrationLocators
from urls import BASE_URL


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    browser.implicitly_wait(5)

    yield browser

    browser.quit()


@pytest.fixture
def registered_user(driver):
    user = {
        "name": "Марина",
        "email": generate_email(),
        "password": generate_password()
    }

    driver.get(BASE_URL)

    driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()
    driver.find_element(*RegistrationLocators.REGISTER_LINK).click()
    driver.find_element(*RegistrationLocators.NAME_INPUT).send_keys(user["name"])
    driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(user["email"])
    driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(user["password"])
    driver.find_element(*RegistrationLocators.REGISTER_BUTTON).click()

    WebDriverWait(driver, 10).until(EC.url_contains("/login"))

    return user
