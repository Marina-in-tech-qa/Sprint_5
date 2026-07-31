from selenium.webdriver.common.by import By

class RegistrationLocators:
    #поле Имя
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/../input") 
    #поле Email
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/../input") 
    #поле пароль
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']") 
    #кнопка регистрации
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']") 
    #кнопка "Личный кабинет"
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']") 
    #ссылка "Зарегистрироваться"
    REGISTER_LINK = (By.XPATH, "//a[@href='/register']")
    #ошибка "Некорректный пароль"
    PASSWORD_ERROR = (By.XPATH, "//p[text()='Некорректный пароль']")
    
class LoginLocators:
    #кнопка "Войти в аккаунт" на главной странице
    LOGIN_TO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    #поле Email
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/../input") 
    #поле пароль
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    #Кнопка "Войти"
    LOGIN_BUTTON =  (By.XPATH, "//button[text()='Войти']")
    #Кнопка "Оформить заказ"
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    #ссылка "Войти" на странице регистрации
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")
    #Ссылка "Восстановить пароль" на странице входа
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[@href='/forgot-password']")

class PersonalAccountLocators:
     # Кнопка «Конструктор» в шапке сайта
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    # Логотип Stellar Burgers
    LOGO = (By.XPATH, "//*[@id='root']/div/header/nav/div/a")
    # Ссылка «Профиль» в личном кабинете
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")
    # Кнопка выхода из аккаунта
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

class ConstructorLocators:
    #Текст "Соберите бургер"
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    #Вкладка "Булки"
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")
    #Вкладка "Соусы"
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")
    #Вкладка "Начинки"
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")
