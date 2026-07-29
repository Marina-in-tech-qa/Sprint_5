from locators import RegistrationLocators, LoginLocators
from urls import BASE_URL

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestPersonalAccount:

    def test_go_to_personal_accoutn(self, driver, registered_user):

        #Act (действия)
        #открыли главную страницу
        driver.get(BASE_URL)

        #переходим на страницу входа, нажимаем кнопку "Личный кабинет"
        driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()

        #вводим данные зарегистрированного пользователя
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user["password"])

        #нажимаем кнопку "Войти"
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        #ждем возвращения на главную страницу
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginLocators.ORDER_BUTTON))

        #нажимаем "Личный кабинет" уже после авторизации
        driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()

        #проверяем переход в профиль
        WebDriverWait(driver, 10).until(EC.url_contains("/account/profile"))
        
        #Assert (проверка)
        #Проверка успешного входа
        assert "/account/profile" in driver.current_url

