from locators import LoginLocators, RegistrationLocators
from urls import BASE_URL

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestLogin:

    def test_login_from_main_page(self, driver, registered_user):

        #Act (действия)
        #открыли главную страницу
        driver.get(BASE_URL)

        #нажать кнопку "Войти в аккаунт"
        driver.find_element(*LoginLocators.LOGIN_TO_ACCOUNT_BUTTON).click()

        #заполнение формы
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user["password"])

        #нажимаем кнопку "Войти"
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        order_button = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginLocators.ORDER_BUTTON))
        
        #Assert (проверка)
        #Проверка успешного входа
        assert order_button.is_displayed()

    def test_login_from_personal_account(self, driver, registered_user):

        #Act (действия)
        #открыли главную страницу
        driver.get(BASE_URL)

        #личный кабинет
        driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()

        #заполнение формы
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user["password"])

        #нажимаем кнопку "Войти"
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        order_button = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginLocators.ORDER_BUTTON))
        
        #Assert (проверка)
        #Проверка успешного входа
        assert order_button.is_displayed()

    def test_login_from_registration_page(self, driver, registered_user):
        #Act (действия)
        #открыли главную страницу
        driver.get(BASE_URL)

        #личный кабинет
        driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()

        #Переход по ссылке "Зарегистрироваться"
        driver.find_element(*RegistrationLocators.REGISTER_LINK).click()

        #Нажимаем ссылку "Войти" на странице регистрации
        driver.find_element(*LoginLocators.LOGIN_LINK).click()

        #заполнение формы
        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user["password"])

        #нажимаем кнопку "Войти"
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        order_button = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginLocators.ORDER_BUTTON))
        
        #Assert (проверка)
        #Проверка успешного входа
        assert order_button.is_displayed()

    def test_login_from_forgot_password_page(self, driver, registered_user):
            #Act (действия)
            #открыли главную страницу
            driver.get(BASE_URL)
    
            #личный кабинет
            driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()
    
            #Переход по ссылке "Восстановить пароль" на странице входа
            driver.find_element(*LoginLocators.FORGOT_PASSWORD_LINK).click()
    
            #Нажимаем ссылку "Войти" на странице восстановления пароля
            driver.find_element(*LoginLocators.LOGIN_LINK).click()
    
            #заполнение формы
            driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
            driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
    
            #нажимаем кнопку "Войти"
            driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
    
            order_button = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(LoginLocators.ORDER_BUTTON))
            
            #Assert (проверка)
            #Проверка успешного входа
            assert order_button.is_displayed()


