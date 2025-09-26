from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    """Page Object Model for Login Page"""
    
    # Locators
    LOGIN_CONTAINER = (By.CLASS_NAME, "login-container")
    LOGIN_CARD = (By.CLASS_NAME, "login-card")
    LOGIN_HEADER = (By.CLASS_NAME, "login-header")
    LOGIN_FORM = (By.CLASS_NAME, "login-form")
    ACCOUNT_NUMBER_INPUT = (By.ID, "accountNumber")
    ACCOUNT_HOLDER_INPUT = (By.ID, "accountHolderName")
    LOGIN_BUTTON = (By.CLASS_NAME, "login-button")
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    LOGIN_FOOTER = (By.CLASS_NAME, "login-footer")
    
    # Page elements
    BANK_TITLE = (By.TAG_NAME, "h1")
    WELCOME_TEXT = (By.TAG_NAME, "p")
    ACCOUNT_NUMBER_LABEL = (By.CSS_SELECTOR, "label[for='accountNumber']")
    ACCOUNT_HOLDER_LABEL = (By.CSS_SELECTOR, "label[for='accountHolderName']")
    DEMO_TEXT = (By.CSS_SELECTOR, ".login-footer p")
    
    def __init__(self, driver, wait):
        super().__init__(driver, wait)
    
    def is_login_page_loaded(self):
        """Check if login page is loaded"""
        return self.is_element_visible(self.LOGIN_CONTAINER)
    
    def get_page_title(self):
        """Get the page title"""
        return self.get_element_text(self.BANK_TITLE)
    
    def get_welcome_text(self):
        """Get welcome text"""
        return self.get_element_text(self.WELCOME_TEXT)
    
    def get_demo_text(self):
        """Get demo text"""
        return self.get_element_text(self.DEMO_TEXT)
    
    def enter_account_number(self, account_number):
        """Enter account number"""
        self.send_keys_to_element(self.ACCOUNT_NUMBER_INPUT, account_number)
    
    def enter_account_holder_name(self, account_holder_name):
        """Enter account holder name"""
        self.send_keys_to_element(self.ACCOUNT_HOLDER_INPUT, account_holder_name)
    
    def click_login_button(self):
        """Click login button"""
        self.click_element(self.LOGIN_BUTTON)
    
    def get_error_message(self):
        """Get error message if present"""
        if self.is_element_visible(self.ERROR_MESSAGE):
            return self.get_element_text(self.ERROR_MESSAGE)
        return None
    
    def is_login_button_enabled(self):
        """Check if login button is enabled"""
        button = self.driver.find_element(*self.LOGIN_BUTTON)
        return button.is_enabled()
    
    def get_account_number_placeholder(self):
        """Get account number placeholder text"""
        return self.get_element_attribute(self.ACCOUNT_NUMBER_INPUT, "placeholder")
    
    def get_account_holder_placeholder(self):
        """Get account holder placeholder text"""
        return self.get_element_attribute(self.ACCOUNT_HOLDER_INPUT, "placeholder")
    
    def get_account_number_value(self):
        """Get account number input value"""
        return self.get_element_attribute(self.ACCOUNT_NUMBER_INPUT, "value")
    
    def get_account_holder_value(self):
        """Get account holder input value"""
        return self.get_element_attribute(self.ACCOUNT_HOLDER_INPUT, "value")
    
    def clear_account_number(self):
        """Clear account number field"""
        element = self.wait_for_clickable(self.ACCOUNT_NUMBER_INPUT)
        element.clear()
    
    def clear_account_holder(self):
        """Clear account holder field"""
        element = self.wait_for_clickable(self.ACCOUNT_HOLDER_INPUT)
        element.clear()
    
    def login(self, account_number, account_holder_name):
        """Complete login process"""
        self.enter_account_number(account_number)
        self.enter_account_holder_name(account_holder_name)
        self.click_login_button()
    
    def is_required_field_validation_present(self):
        """Check if required field validation is present"""
        account_number_input = self.driver.find_element(*self.ACCOUNT_NUMBER_INPUT)
        account_holder_input = self.driver.find_element(*self.ACCOUNT_HOLDER_INPUT)
        return account_number_input.get_attribute("required") is not None and \
               account_holder_input.get_attribute("required") is not None
