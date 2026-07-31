from locators import RegistrationLocators
from urls import BASE_URL
from data import generate_email, generate_password

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestRegistration:

    def test_successful_registration(self, driver):
        #Arrange (подготовка)
        email = generate_email()
        password = generate_password()

        #Act (действия)
        #открыли главную страницу
        driver.get(BASE_URL)

        #личный кабинет
        driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()

        #Переход по ссылке "Зарегистрироваться"
        driver.find_element(*RegistrationLocators.REGISTER_LINK).click()

        #заполнение формы
        driver.find_element(*RegistrationLocators.NAME_INPUT).send_keys("Марина")
        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(password)

        #нажимаем кнопку регистрации
        driver.find_element(*RegistrationLocators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 10).until(EC.url_contains("/login"))
        
        #Assert (проверка)
        #Проверка успешной регистрации
        assert "/login" in driver.current_url

    def test_registration_with_short_password_shows_error(self, driver):
        # Arrange
        email = generate_email()
        short_password = "12345"

        #Act (действия)
        #открыли главную страницу
        driver.get(BASE_URL)

        #личный кабинет
        driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()
        
        #Переход по ссылке "Зарегистрироваться"
        driver.find_element(*RegistrationLocators.REGISTER_LINK).click()
        
        #заполнение формы
        driver.find_element(*RegistrationLocators.NAME_INPUT).send_keys("Марина")
        driver.find_element(*RegistrationLocators.EMAIL_INPUT).send_keys(email)
        driver.find_element(*RegistrationLocators.PASSWORD_INPUT).send_keys(short_password)
        
        #нажимаем кнопку регистрации
        driver.find_element(*RegistrationLocators.REGISTER_BUTTON).click()

        error_message = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.PASSWORD_ERROR))

        # Assert
        assert error_message.text == "Некорректный пароль"



