from locators import ConstructorLocators
from urls import BASE_URL

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestConstructor:

    def test_go_to_sauces_section(self, driver):
        driver.get(BASE_URL)

        sauces_tab = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(ConstructorLocators.SAUCES_TAB))
        sauces_tab.click()

        WebDriverWait(driver, 10).until(lambda browser: "tab_tab_type_current" in browser.find_element(*ConstructorLocators.SAUCES_TAB).get_attribute("class"))

        assert "tab_tab_type_current" in driver.find_element(*ConstructorLocators.SAUCES_TAB).get_attribute("class")


    def test_go_to_fillings_section(self, driver):
        driver.get(BASE_URL)

        fillings_tab = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(ConstructorLocators.FILLINGS_TAB))
        fillings_tab.click()

        WebDriverWait(driver, 10).until(lambda browser: "tab_tab_type_current" in browser.find_element(*ConstructorLocators.FILLINGS_TAB).get_attribute("class"))

        assert "tab_tab_type_current" in driver.find_element(*ConstructorLocators.FILLINGS_TAB).get_attribute("class")

    def test_go_to_buns_section(self, driver):
        driver.get(BASE_URL)

        # Сначала уходим с вкладки «Булки»
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(ConstructorLocators.SAUCES_TAB)).click()

        # Возвращаемся к вкладке «Булки»
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(ConstructorLocators.BUNS_TAB)).click()

        WebDriverWait(driver, 10).until(lambda browser: "tab_tab_type_current" in browser.find_element(*ConstructorLocators.BUNS_TAB).get_attribute("class"))

        assert "tab_tab_type_current" in driver.find_element(*ConstructorLocators.BUNS_TAB).get_attribute("class")
