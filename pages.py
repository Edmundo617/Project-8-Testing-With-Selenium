from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import helpers


class UrbanRoutesPage:
    # Locators (WHERE things are on the page)
    FROM_LOCATOR = (By.ID, 'from')
    TO_LOCATOR = (By.ID, 'to')
    CALL_TAXI_BUTTON_LOCATOR = (By.XPATH, '//button[contains(text(), "Call a taxi")]')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Methods (WHAT actions to take)
    def enter_from_location(self, from_text):
        self.wait.until(EC.visibility_of_element_located(self.FROM_LOCATOR)).send_keys(from_text)

    def enter_to_location(self, to_text):
        self.wait.until(EC.visibility_of_element_located(self.TO_LOCATOR)).send_keys(to_text)

    def get_from(self):
        return self.driver.find_element(*self.FROM_LOCATOR).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.TO_LOCATOR).get_property('value')

    def click_call_taxi_button(self):
        self.wait.until(EC.element_to_be_clickable(self.CALL_TAXI_BUTTON_LOCATOR)).click()

    def set_route(self, from_address, to_address):
        self.enter_from_location(from_address)
        self.enter_to_location(to_address)
        self.click_call_taxi_button()