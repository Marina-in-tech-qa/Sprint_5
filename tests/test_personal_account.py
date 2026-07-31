from locators import RegistrationLocators, LoginLocators, PersonalAccountLocators, ConstructorLocators
from urls import BASE_URL

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestPersonalAccount:
    # Авторизует пользователя и оставляет его на главной странице
    def login(self, driver, registered_user):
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



    def test_go_to_personal_accoutn(self, driver, registered_user):
        #Авторизируем пользователя
        self.login(driver, registered_user)

        #переходим в личный кабинет
        driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()
      
        #проверяем переход в профиль
        WebDriverWait(driver, 10).until(EC.url_contains("/account/profile"))
        
        #Assert (проверка)
        #Проверка успешного входа
        assert "/account/profile" in driver.current_url


    def test_go_to_consrtuctor(self, driver, registered_user):
        #Авторизируем пользователя
        self.login(driver, registered_user)

        #переходим в личный кабинет
        driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()

        #нажимаем на кнопку «Конструктор» в шапке сайта
        driver.find_element(*PersonalAccountLocators.CONSTRUCTOR_BUTTON).click()

        #проверяем переход в конструктор
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ConstructorLocators.CONSTRUCTOR_TITLE))
                
        #Assert (проверка)
        #Проверка перехода
        assert driver.find_element(*ConstructorLocators.CONSTRUCTOR_TITLE).is_displayed()


    def test_go_to_consrtuctor_from_logo(self, driver, registered_user):
        #Авторизируем пользователя
        self.login(driver, registered_user)

        #переходим в личный кабинет
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(RegistrationLocators.PERSONAL_ACCOUNT_BUTTON)).click()

        #Ждем, что личный кабинет действительно открылся
        WebDriverWait(driver, 10).until(EC.url_contains("/account/profile"))

        #нажимаем на логотип в шапке сайта
        logo = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(PersonalAccountLocators.LOGO))
        logo.click()

        #проверяем возвращение в конструктор
        constructor_title = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(ConstructorLocators.CONSTRUCTOR_TITLE))
                
        #Assert (проверка)
        #Проверка перехода
        assert constructor_title.is_displayed()


    def test_logout(self, driver, registered_user):
        #Авторизируем пользователя
        self.login(driver, registered_user)

        #переходим в личный кабинет
        driver.find_element(*RegistrationLocators.PERSONAL_ACCOUNT_BUTTON).click()

        #нажимаем кнопку "Выход"
        driver.find_element(*PersonalAccountLocators.LOGOUT_BUTTON).click()

        #Ждем перехода на страницу входа
        WebDriverWait(driver, 10).until(EC.url_contains("/login"))
                
        #Assert (проверка)
        #Проверяем, что открылась страница авторизации
        assert "/login" in driver.current_url        
                