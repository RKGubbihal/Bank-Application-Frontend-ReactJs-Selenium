from selenium.webdriver.common.by import By
from .base_page import BasePage

class TransferPage(BasePage):
    """Page Object Model for Transfer Page"""
    
    # Locators
    TRANSFER_CONTAINER = (By.CLASS_NAME, "transfer-container")
    TRANSFER_HEADER = (By.CLASS_NAME, "transfer-header")
    TRANSFER_MAIN = (By.CLASS_NAME, "transfer-main")
    TRANSFER_NAV = (By.CLASS_NAME, "transfer-nav")
    USER_INFO = (By.CLASS_NAME, "user-info")
    LOGOUT_BUTTON = (By.CLASS_NAME, "logout-button")
    
    # Transfer form elements
    TRANSFER_SECTION = (By.CLASS_NAME, "transfer-section")
    TRANSFER_FORM_CONTAINER = (By.CLASS_NAME, "transfer-form-container")
    TRANSFER_FORM = (By.CLASS_NAME, "transfer-form")
    FROM_ACCOUNT_SELECT = (By.ID, "fromAccount")
    TO_ACCOUNT_SELECT = (By.ID, "toAccount")
    AMOUNT_INPUT = (By.ID, "amount")
    TRANSFER_BUTTON = (By.CLASS_NAME, "transfer-button")
    
    # Form labels
    FROM_ACCOUNT_LABEL = (By.CSS_SELECTOR, "label[for='fromAccount']")
    TO_ACCOUNT_LABEL = (By.CSS_SELECTOR, "label[for='toAccount']")
    AMOUNT_LABEL = (By.CSS_SELECTOR, "label[for='amount']")
    
    # Accounts overview
    ACCOUNTS_OVERVIEW = (By.CLASS_NAME, "accounts-overview")
    ACCOUNTS_GRID = (By.CLASS_NAME, "accounts-grid")
    ACCOUNT_CARD = (By.CLASS_NAME, "account-card")
    ACCOUNT_INFO = (By.CLASS_NAME, "account-info")
    BALANCE = (By.CLASS_NAME, "balance")
    
    # Error and success messages
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "success-message")
    
    # Insufficient accounts section
    INSUFFICIENT_ACCOUNTS = (By.CLASS_NAME, "insufficient-accounts")
    CREATE_ACCOUNT_LINK = (By.CLASS_NAME, "create-account-link")
    
    # Loading elements
    LOADING = (By.CLASS_NAME, "loading")
    
    # Navigation elements
    NAV_LINK = (By.CLASS_NAME, "nav-link")
    
    # Text elements
    TRANSFER_TITLE = (By.TAG_NAME, "h1")
    WELCOME_MESSAGE = (By.CSS_SELECTOR, ".user-info span")
    TRANSFER_FUNDS_TITLE = (By.XPATH, "//h3[contains(text(), 'Transfer Funds Between Accounts')]")
    
    def __init__(self, driver, wait):
        super().__init__(driver, wait)
    
    def is_transfer_page_loaded(self):
        """Check if transfer page is loaded"""
        return self.is_element_visible(self.TRANSFER_CONTAINER)
    
    def get_transfer_title(self):
        """Get the transfer page title"""
        return self.get_element_text(self.TRANSFER_TITLE)
    
    def get_welcome_message(self):
        """Get the welcome message"""
        return self.get_element_text(self.WELCOME_MESSAGE)
    
    def is_insufficient_accounts_displayed(self):
        """Check if insufficient accounts message is displayed"""
        return self.is_element_visible(self.INSUFFICIENT_ACCOUNTS)
    
    def get_insufficient_accounts_message(self):
        """Get insufficient accounts message"""
        if self.is_insufficient_accounts_displayed():
            return self.get_element_text(self.INSUFFICIENT_ACCOUNTS)
        return None
    
    def click_create_account_link(self):
        """Click create account link"""
        self.click_element(self.CREATE_ACCOUNT_LINK)
    
    def is_transfer_form_visible(self):
        """Check if transfer form is visible"""
        return self.is_element_visible(self.TRANSFER_FORM)
    
    def get_from_account_options(self):
        """Get all from account options"""
        select_element = self.driver.find_element(*self.FROM_ACCOUNT_SELECT)
        options = select_element.find_elements(By.TAG_NAME, "option")
        return [option.text for option in options[1:]]  # Skip first empty option
    
    def get_to_account_options(self):
        """Get all to account options"""
        select_element = self.driver.find_element(*self.TO_ACCOUNT_SELECT)
        options = select_element.find_elements(By.TAG_NAME, "option")
        return [option.text for option in options[1:]]  # Skip first empty option
    
    def select_from_account(self, account_text):
        """Select from account by visible text"""
        from_select = self.wait_for_clickable(self.FROM_ACCOUNT_SELECT)
        from_select.click()
        option = (By.XPATH, f"//option[contains(text(), '{account_text}')]")
        self.click_element(option)
    
    def select_to_account(self, account_text):
        """Select to account by visible text"""
        to_select = self.wait_for_clickable(self.TO_ACCOUNT_SELECT)
        to_select.click()
        option = (By.XPATH, f"//option[contains(text(), '{account_text}')]")
        self.click_element(option)
    
    def enter_transfer_amount(self, amount):
        """Enter transfer amount"""
        self.send_keys_to_element(self.AMOUNT_INPUT, amount)
    
    def get_transfer_amount(self):
        """Get transfer amount value"""
        return self.get_element_attribute(self.AMOUNT_INPUT, "value")
    
    def click_transfer_button(self):
        """Click transfer button"""
        self.click_element(self.TRANSFER_BUTTON)
    
    def is_transfer_button_enabled(self):
        """Check if transfer button is enabled"""
        button = self.driver.find_element(*self.TRANSFER_BUTTON)
        return button.is_enabled()
    
    def get_transfer_button_text(self):
        """Get transfer button text"""
        return self.get_element_text(self.TRANSFER_BUTTON)
    
    def is_error_message_displayed(self):
        """Check if error message is displayed"""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_error_message(self):
        """Get error message if present"""
        if self.is_error_message_displayed():
            return self.get_element_text(self.ERROR_MESSAGE)
        return None
    
    def is_success_message_displayed(self):
        """Check if success message is displayed"""
        return self.is_element_visible(self.SUCCESS_MESSAGE)
    
    def get_success_message(self):
        """Get success message if present"""
        if self.is_success_message_displayed():
            return self.get_element_text(self.SUCCESS_MESSAGE)
        return None
    
    def get_accounts_overview(self):
        """Get accounts overview section"""
        if self.is_element_visible(self.ACCOUNTS_OVERVIEW):
            return self.get_element_text(self.ACCOUNTS_OVERVIEW)
        return None
    
    def get_accounts_list(self):
        """Get list of accounts in overview"""
        accounts = []
        if self.is_element_visible(self.ACCOUNTS_GRID):
            account_cards = self.driver.find_elements(*self.ACCOUNT_CARD)
            for card in account_cards:
                account_info = card.find_element(*self.ACCOUNT_INFO)
                account_number = account_info.find_element(By.TAG_NAME, "h4").text
                account_holder = account_info.find_elements(By.TAG_NAME, "p")[0].text
                balance = account_info.find_element(*self.BALANCE).text
                accounts.append({
                    'account_number': account_number,
                    'account_holder': account_holder,
                    'balance': balance
                })
        return accounts
    
    def get_accounts_count(self):
        """Get count of accounts"""
        if self.is_element_visible(self.ACCOUNTS_GRID):
            account_cards = self.driver.find_elements(*self.ACCOUNT_CARD)
            return len(account_cards)
        return 0
    
    def is_loading_displayed(self):
        """Check if loading is displayed"""
        return self.is_element_visible(self.LOADING)
    
    def wait_for_transfer_page_to_load(self):
        """Wait for transfer page to load completely"""
        self.wait_for_visible(self.TRANSFER_CONTAINER)
        if not self.is_insufficient_accounts_displayed():
            self.wait_for_visible(self.TRANSFER_FORM)
    
    def get_form_labels(self):
        """Get all form labels"""
        labels = []
        labels.append(self.get_element_text(self.FROM_ACCOUNT_LABEL))
        labels.append(self.get_element_text(self.TO_ACCOUNT_LABEL))
        labels.append(self.get_element_text(self.AMOUNT_LABEL))
        return labels
    
    def get_amount_placeholder(self):
        """Get amount input placeholder"""
        return self.get_element_attribute(self.AMOUNT_INPUT, "placeholder")
    
    def get_amount_attributes(self):
        """Get amount input attributes"""
        amount_input = self.driver.find_element(*self.AMOUNT_INPUT)
        return {
            'type': amount_input.get_attribute('type'),
            'step': amount_input.get_attribute('step'),
            'min': amount_input.get_attribute('min'),
            'required': amount_input.get_attribute('required')
        }
    
    def clear_amount_field(self):
        """Clear amount field"""
        amount_input = self.wait_for_clickable(self.AMOUNT_INPUT)
        amount_input.clear()
    
    def is_same_account_selected(self):
        """Check if same account is selected for both from and to"""
        from_select = self.driver.find_element(*self.FROM_ACCOUNT_SELECT)
        to_select = self.driver.find_element(*self.TO_ACCOUNT_SELECT)
        from_value = from_select.get_attribute('value')
        to_value = to_select.get_attribute('value')
        return from_value == to_value and from_value != ""
    
    def get_selected_from_account(self):
        """Get selected from account value"""
        from_select = self.driver.find_element(*self.FROM_ACCOUNT_SELECT)
        return from_select.get_attribute('value')
    
    def get_selected_to_account(self):
        """Get selected to account value"""
        to_select = self.driver.find_element(*self.TO_ACCOUNT_SELECT)
        return to_select.get_attribute('value')
    
    def click_navigation_link(self, link_text):
        """Click navigation link by text"""
        nav_link = (By.XPATH, f"//a[contains(text(), '{link_text}')]")
        self.click_element(nav_link)
    
    def get_navigation_links(self):
        """Get all navigation links"""
        return self.driver.find_elements(*self.NAV_LINK)
    
    def is_navigation_visible(self):
        """Check if navigation is visible"""
        return self.is_element_visible(self.NAV_LINK)
    
    def perform_transfer(self, from_account, to_account, amount):
        """Perform complete transfer process"""
        self.select_from_account(from_account)
        self.select_to_account(to_account)
        self.enter_transfer_amount(amount)
        self.click_transfer_button()
    
    def validate_transfer_form(self):
        """Validate transfer form elements"""
        validations = {}
        validations['from_account_required'] = self.driver.find_element(*self.FROM_ACCOUNT_SELECT).get_attribute('required') is not None
        validations['to_account_required'] = self.driver.find_element(*self.TO_ACCOUNT_SELECT).get_attribute('required') is not None
        validations['amount_required'] = self.driver.find_element(*self.AMOUNT_INPUT).get_attribute('required') is not None
        return validations