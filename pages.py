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

    # Tariff locators
    SUPPORTIVE_PLAN_LOCATOR = (By.XPATH, '//div[@class="tcard-title" and text()="Supportive"]')
    SUPPORTIVE_PLAN_ACTIVE_LOCATOR = (By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-title" and text()="Supportive"]')

    # Phone number locators
    PHONE_NUMBER_FIELD_LOCATOR = (By.CLASS_NAME, 'np-text')
    PHONE_INPUT_LOCATOR = (By.ID, 'phone')
    NEXT_BUTTON_LOCATOR = (By.XPATH, '//button[text()="Next"]')
    SMS_CODE_INPUT_LOCATOR = (By.ID, 'code')
    CONFIRM_BUTTON_LOCATOR = (By.XPATH, '//button[text()="Confirm"]')

    # Payment method / Credit card locators
    PAYMENT_METHOD_BUTTON_LOCATOR = (By.CLASS_NAME, 'pp-text')
    ADD_CARD_BUTTON_LOCATOR = (By.CLASS_NAME, 'pp-plus-container')
    CARD_NUMBER_INPUT_LOCATOR = (By.ID, 'number')
    CARD_CODE_INPUT_LOCATOR = (By.XPATH, '//input[@id="code" and @class="card-input"]')
    LINK_CARD_BUTTON_LOCATOR = (By.XPATH, '//button[text()="Link"]')
    CLOSE_PAYMENT_MODAL_LOCATOR = (By.XPATH, '//div[@class="payment-picker open"]//button[@class="close-button section-close"]')
    PAYMENT_METHOD_VALUE_LOCATOR = (By.CLASS_NAME, 'pp-value-text')

    # Comment for driver locator
    COMMENT_INPUT_LOCATOR = (By.ID, 'comment')

    # Blanket and handkerchiefs locators (separate click and assert selectors)
    BLANKET_AND_HANDKERCHIEFS_SLIDER_LOCATOR = (By.XPATH, '//div[@class="r-sw-label" and text()="Blanket and handkerchiefs"]/following-sibling::div//span[@class="slider round"]')
    BLANKET_AND_HANDKERCHIEFS_CHECKBOX_LOCATOR = (By.XPATH, '//div[@class="r-sw-label" and text()="Blanket and handkerchiefs"]/following-sibling::div//input[@class="switch-input"]')

    # Ice cream locators
    ICE_CREAM_PLUS_BUTTON_LOCATOR = (By.XPATH, '//div[@class="r-counter-label" and text()="Ice cream"]/following-sibling::div//div[@class="counter-plus"]')
    ICE_CREAM_COUNT_LOCATOR = (By.XPATH, '//div[@class="r-counter-label" and text()="Ice cream"]/following-sibling::div//div[@class="counter-value"]')

    # Order taxi locators
    ORDER_TAXI_BUTTON_LOCATOR = (By.CLASS_NAME, 'smart-button')
    CAR_SEARCH_MODAL_LOCATOR = (By.CLASS_NAME, 'order-header-title')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # Route methods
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

    # Tariff methods
    def select_supportive_plan(self):
        if len(self.driver.find_elements(*self.SUPPORTIVE_PLAN_ACTIVE_LOCATOR)) == 0:
            self.wait.until(EC.element_to_be_clickable(self.SUPPORTIVE_PLAN_LOCATOR)).click()

    def get_active_tariff(self):
        return self.wait.until(EC.visibility_of_element_located(self.SUPPORTIVE_PLAN_ACTIVE_LOCATOR)).text

    # Phone number methods
    def set_phone(self, number):
        self.wait.until(EC.element_to_be_clickable(self.PHONE_NUMBER_FIELD_LOCATOR)).click()
        self.wait.until(EC.visibility_of_element_located(self.PHONE_INPUT_LOCATOR)).send_keys(number)
        self.wait.until(EC.element_to_be_clickable(self.NEXT_BUTTON_LOCATOR)).click()
        code = helpers.retrieve_phone_code(self.driver)
        self.wait.until(EC.visibility_of_element_located(self.SMS_CODE_INPUT_LOCATOR)).send_keys(code)
        self.wait.until(EC.element_to_be_clickable(self.CONFIRM_BUTTON_LOCATOR)).click()

    def get_phone(self):
        return self.driver.find_element(*self.PHONE_NUMBER_FIELD_LOCATOR).text

    # Credit card methods
    def add_card(self, card_number, card_code):
        self.wait.until(EC.element_to_be_clickable(self.PAYMENT_METHOD_BUTTON_LOCATOR)).click()
        self.wait.until(EC.element_to_be_clickable(self.ADD_CARD_BUTTON_LOCATOR)).click()
        self.wait.until(EC.visibility_of_element_located(self.CARD_NUMBER_INPUT_LOCATOR)).send_keys(card_number)
        code_field = self.wait.until(EC.visibility_of_element_located(self.CARD_CODE_INPUT_LOCATOR))
        code_field.send_keys(card_code)
        # Press TAB to move focus out of the CVV field so the Link button becomes clickable
        code_field.send_keys(Keys.TAB)
        self.wait.until(EC.element_to_be_clickable(self.LINK_CARD_BUTTON_LOCATOR)).click()
        self.wait.until(EC.element_to_be_clickable(self.CLOSE_PAYMENT_MODAL_LOCATOR)).click()

    def get_payment_method(self):
        return self.driver.find_element(*self.PAYMENT_METHOD_VALUE_LOCATOR).text

    # Comment methods
    def set_comment(self, message):
        self.wait.until(EC.visibility_of_element_located(self.COMMENT_INPUT_LOCATOR)).send_keys(message)

    def get_comment(self):
        return self.driver.find_element(*self.COMMENT_INPUT_LOCATOR).get_property('value')

    # Blanket and handkerchiefs methods
    def toggle_blanket_and_handkerchiefs(self):
        self.wait.until(EC.element_to_be_clickable(self.BLANKET_AND_HANDKERCHIEFS_SLIDER_LOCATOR)).click()

    def is_blanket_and_handkerchiefs_selected(self):
        return self.driver.find_element(*self.BLANKET_AND_HANDKERCHIEFS_CHECKBOX_LOCATOR).is_selected()

    # Ice cream methods
    def order_ice_cream(self, count=2):
        plus_button = self.wait.until(EC.element_to_be_clickable(self.ICE_CREAM_PLUS_BUTTON_LOCATOR))
        for _ in range(count):
            plus_button.click()

    def get_ice_cream_count(self):
        return int(self.driver.find_element(*self.ICE_CREAM_COUNT_LOCATOR).text)

    # Order taxi methods
    def click_order_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.ORDER_TAXI_BUTTON_LOCATOR)).click()

    def is_car_search_modal_displayed(self):
        return self.wait.until(EC.visibility_of_element_located(self.CAR_SEARCH_MODAL_LOCATOR)).is_displayed()