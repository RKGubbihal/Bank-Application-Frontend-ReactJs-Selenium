from selenium.webdriver.common.by import By
from .base_page import BasePage

class AccountDetailsPage(BasePage):
    """Page Object Model for Account Details Page"""
    
    # Locators
    ACCOUNT_DETAILS_CONTAINER = (By.CLASS_NAME, "account-details-container")
    ACCOUNT_HEADER = (By.CLASS_NAME, "account-header")
    ACCOUNT_MAIN = (By.CLASS_NAME, "account-main")
    ACCOUNT_NAV = (By.CLASS_NAME, "account-nav")
    USER_INFO = (By.CLASS_NAME, "user-info")
    LOGOUT_BUTTON = (By.CLASS_NAME, "logout-button")
    
    # Account actions
    ACCOUNT_ACTIONS = (By.CLASS_NAME, "account-actions")
    CREATE_ACCOUNT_BUTTON = (By.CLASS_NAME, "create-account-button")
    QUICK_CREATE_BUTTON = (By.XPATH, "//button[contains(text(), 'Quick Create') or contains(text(), 'Cancel')]")
    
    # Create account form
    CREATE_ACCOUNT_FORM = (By.CLASS_NAME, "create-account-form")
    FORM_GROUP = (By.CLASS_NAME, "form-group")
    SUBMIT_BUTTON = (By.CLASS_NAME, "submit-button")
    
    # Form inputs
    ACCOUNT_HOLDER_NAME_INPUT = (By.XPATH, "//input[@placeholder='Enter account holder name']")
    INITIAL_BALANCE_INPUT = (By.XPATH, "//input[@placeholder='Enter initial balance']")
    
    # Accounts section
    ACCOUNTS_SECTION = (By.CLASS_NAME, "accounts-section")
    ACCOUNTS_GRID = (By.CLASS_NAME, "accounts-grid")
    ACCOUNT_CARD = (By.CLASS_NAME, "account-card")
    ACCOUNT_HEADER_CARD = (By.CLASS_NAME, "account-header-card")
    ACCOUNT_INFO = (By.CLASS_NAME, "account-info")
    ACCOUNT_ACTIONS_CARD = (By.CLASS_NAME, "account-actions")
    
    # Account action buttons
    DELETE_BUTTON = (By.CLASS_NAME, "delete-button")
    DEPOSIT_BUTTON = (By.CLASS_NAME, "deposit")
    WITHDRAW_BUTTON = (By.CLASS_NAME, "withdraw")
    ACTION_BUTTON = (By.CLASS_NAME, "action-button")
    
    # Account information elements
    ACCOUNT_NUMBER = (By.TAG_NAME, "h4")
    ACCOUNT_HOLDER = (By.TAG_NAME, "p")
    BALANCE = (By.CLASS_NAME, "balance")
    
    # Error and success messages
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "success-message")
    
    # No accounts section
    NO_ACCOUNTS = (By.CLASS_NAME, "no-accounts")
    
    # Loading elements
    LOADING = (By.CLASS_NAME, "loading")
    
    # Navigation elements
    NAV_LINK = (By.CLASS_NAME, "nav-link")
    
    # Text elements
    ACCOUNT_TITLE = (By.TAG_NAME, "h1")
    WELCOME_MESSAGE = (By.CSS_SELECTOR, ".user-info span")
    ACCOUNTS_COUNT = (By.XPATH, "//h3[contains(text(), 'All Accounts')]")
    
    def __init__(self, driver, wait):
        super().__init__(driver, wait)
    
    def is_account_details_page_loaded(self):
        """Check if account details page is loaded"""
        return self.is_element_visible(self.ACCOUNT_DETAILS_CONTAINER)
    
    def get_account_title(self):
        """Get the account details page title"""
        return self.get_element_text(self.ACCOUNT_TITLE)
    
    def get_welcome_message(self):
        """Get the welcome message"""
        return self.get_element_text(self.WELCOME_MESSAGE)
    
    def get_accounts_count(self):
        """Get the total accounts count"""
        if self.is_element_visible(self.ACCOUNTS_COUNT):
            count_text = self.get_element_text(self.ACCOUNTS_COUNT)
            # Extract number from text like "All Accounts (5)"
            import re
            match = re.search(r'\((\d+)\)', count_text)
            return int(match.group(1)) if match else 0
        return 0
    
    def click_logout_button(self):
        """Click logout button"""
        self.click_element(self.LOGOUT_BUTTON)
    
    def is_logout_button_visible(self):
        """Check if logout button is visible"""
        return self.is_element_visible(self.LOGOUT_BUTTON)
    
    def click_create_new_account_button(self):
        """Click 'Create New Account' button"""
        self.click_element(self.CREATE_ACCOUNT_BUTTON)
    
    def click_quick_create_button(self):
        """Click 'Quick Create' button"""
        self.click_element(self.QUICK_CREATE_BUTTON)
    
    def is_create_account_form_visible(self):
        """Check if create account form is visible"""
        return self.is_element_visible(self.CREATE_ACCOUNT_FORM)
    
    def enter_account_holder_name(self, name):
        """Enter account holder name in quick create form"""
        self.send_keys_to_element(self.ACCOUNT_HOLDER_NAME_INPUT, name)
    
    def enter_initial_balance(self, balance):
        """Enter initial balance in quick create form"""
        self.send_keys_to_element(self.INITIAL_BALANCE_INPUT, balance)
    
    def click_submit_button(self):
        """Click submit button in create account form"""
        self.click_element(self.SUBMIT_BUTTON)
    
    def get_account_holder_name_value(self):
        """Get account holder name input value"""
        return self.get_element_attribute(self.ACCOUNT_HOLDER_NAME_INPUT, "value")
    
    def get_initial_balance_value(self):
        """Get initial balance input value"""
        return self.get_element_attribute(self.INITIAL_BALANCE_INPUT, "value")
    
    def is_no_accounts_displayed(self):
        """Check if no accounts message is displayed"""
        return self.is_element_visible(self.NO_ACCOUNTS)
    
    def get_no_accounts_message(self):
        """Get no accounts message"""
        if self.is_no_accounts_displayed():
            return self.get_element_text(self.NO_ACCOUNTS)
        return None
    
    def get_accounts_list(self):
        """Get list of all accounts"""
        accounts = []
        if self.is_element_visible(self.ACCOUNTS_GRID):
            account_cards = self.driver.find_elements(*self.ACCOUNT_CARD)
            for card in account_cards:
                account_header = card.find_element(*self.ACCOUNT_HEADER_CARD)
                account_number = account_header.find_element(*self.ACCOUNT_NUMBER).text
                
                account_info = card.find_element(*self.ACCOUNT_INFO)
                account_holder = account_info.find_elements(*self.ACCOUNT_HOLDER)[0].text
                balance = account_info.find_element(*self.BALANCE).text
                
                accounts.append({
                    'account_number': account_number,
                    'account_holder': account_holder,
                    'balance': balance
                })
        return accounts
    
    def get_accounts_count_displayed(self):
        """Get count of accounts displayed"""
        if self.is_element_visible(self.ACCOUNTS_GRID):
            account_cards = self.driver.find_elements(*self.ACCOUNT_CARD)
            return len(account_cards)
        return 0
    
    def get_account_by_number(self, account_number):
        """Get specific account by account number"""
        accounts = self.get_accounts_list()
        for account in accounts:
            if account['account_number'] == f"Account #{account_number}":
                return account
        return None
    
    def click_delete_account(self, account_number):
        """Click delete button for specific account"""
        account_card = self.get_account_card_by_number(account_number)
        if account_card:
            delete_button = account_card.find_element(*self.DELETE_BUTTON)
            delete_button.click()
    
    def click_deposit_button(self, account_number):
        """Click deposit button for specific account"""
        account_card = self.get_account_card_by_number(account_number)
        if account_card:
            deposit_button = account_card.find_element(*self.DEPOSIT_BUTTON)
            deposit_button.click()
    
    def click_withdraw_button(self, account_number):
        """Click withdraw button for specific account"""
        account_card = self.get_account_card_by_number(account_number)
        if account_card:
            withdraw_button = account_card.find_element(*self.WITHDRAW_BUTTON)
            withdraw_button.click()
    
    def get_account_card_by_number(self, account_number):
        """Get account card element by account number"""
        account_cards = self.driver.find_elements(*self.ACCOUNT_CARD)
        for card in account_cards:
            account_header = card.find_element(*self.ACCOUNT_HEADER_CARD)
            card_account_number = account_header.find_element(*self.ACCOUNT_NUMBER).text
            if card_account_number == f"Account #{account_number}":
                return card
        return None
    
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
    
    def is_loading_displayed(self):
        """Check if loading is displayed"""
        return self.is_element_visible(self.LOADING)
    
    def wait_for_account_details_to_load(self):
        """Wait for account details page to load completely"""
        self.wait_for_visible(self.ACCOUNT_DETAILS_CONTAINER)
        self.wait_for_visible(self.ACCOUNTS_SECTION)
    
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
    
    def get_account_balance(self, account_number):
        """Get balance for specific account"""
        account = self.get_account_by_number(account_number)
        if account:
            return account['balance']
        return None
    
    def get_account_holder_name(self, account_number):
        """Get account holder name for specific account"""
        account = self.get_account_by_number(account_number)
        if account:
            return account['account_holder']
        return None
    
    def is_delete_button_visible(self, account_number):
        """Check if delete button is visible for specific account"""
        account_card = self.get_account_card_by_number(account_number)
        if account_card:
            try:
                delete_button = account_card.find_element(*self.DELETE_BUTTON)
                return delete_button.is_displayed()
            except:
                return False
        return False
    
    def is_deposit_button_visible(self, account_number):
        """Check if deposit button is visible for specific account"""
        account_card = self.get_account_card_by_number(account_number)
        if account_card:
            try:
                deposit_button = account_card.find_element(*self.DEPOSIT_BUTTON)
                return deposit_button.is_displayed()
            except:
                return False
        return False
    
    def is_withdraw_button_visible(self, account_number):
        """Check if withdraw button is visible for specific account"""
        account_card = self.get_account_card_by_number(account_number)
        if account_card:
            try:
                withdraw_button = account_card.find_element(*self.WITHDRAW_BUTTON)
                return withdraw_button.is_displayed()
            except:
                return False
        return False
    
    def create_account_quick(self, account_holder_name, initial_balance):
        """Create account using quick create form"""
        self.click_quick_create_button()
        self.enter_account_holder_name(account_holder_name)
        self.enter_initial_balance(initial_balance)
        self.click_submit_button()
    
    def get_form_validation_attributes(self):
        """Get form validation attributes"""
        validations = {}
        try:
            name_input = self.driver.find_element(*self.ACCOUNT_HOLDER_NAME_INPUT)
            balance_input = self.driver.find_element(*self.INITIAL_BALANCE_INPUT)
            validations['name_required'] = name_input.get_attribute('required') is not None
            validations['balance_required'] = balance_input.get_attribute('required') is not None
            validations['balance_type'] = balance_input.get_attribute('type')
            validations['balance_step'] = balance_input.get_attribute('step')
        except:
            pass
        return validations