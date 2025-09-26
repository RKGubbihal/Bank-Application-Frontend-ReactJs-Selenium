from selenium.webdriver.common.by import By
from .base_page import BasePage

class TransactionHistoryPage(BasePage):
    """Page Object Model for Transaction History Page"""
    
    # Locators
    TRANSACTION_HISTORY_CONTAINER = (By.CLASS_NAME, "transaction-history-container")
    TRANSACTION_HEADER = (By.CLASS_NAME, "transaction-header")
    TRANSACTION_MAIN = (By.CLASS_NAME, "transaction-main")
    TRANSACTION_NAV = (By.CLASS_NAME, "transaction-nav")
    USER_INFO = (By.CLASS_NAME, "user-info")
    LOGOUT_BUTTON = (By.CLASS_NAME, "logout-button")
    
    # Account selection
    ACCOUNT_SELECTION = (By.CLASS_NAME, "account-selection")
    ACCOUNTS_LIST = (By.CLASS_NAME, "accounts-list")
    ACCOUNT_ITEM = (By.CLASS_NAME, "account-item")
    ACCOUNT_INFO = (By.CLASS_NAME, "account-info")
    BALANCE = (By.CLASS_NAME, "balance")
    SELECTED_ACCOUNT = (By.CLASS_NAME, "selected")
    
    # No accounts section
    NO_ACCOUNTS = (By.CLASS_NAME, "no-accounts")
    
    # Transaction details
    TRANSACTION_DETAILS = (By.CLASS_NAME, "transaction-details")
    ACCOUNT_SUMMARY = (By.CLASS_NAME, "account-summary")
    SUMMARY_INFO = (By.CLASS_NAME, "summary-info")
    TRANSACTIONS_SECTION = (By.CLASS_NAME, "transactions-section")
    TRANSACTIONS_LIST = (By.CLASS_NAME, "transactions-list")
    TRANSACTION_ITEM = (By.CLASS_NAME, "transaction-item")
    
    # Transaction elements
    TRANSACTION_INFO = (By.CLASS_NAME, "transaction-info")
    TRANSACTION_TYPE = (By.CLASS_NAME, "transaction-type")
    TYPE_BADGE = (By.CLASS_NAME, "type-badge")
    TRANSACTION_DETAILS_INFO = (By.CLASS_NAME, "transaction-details")
    DESCRIPTION = (By.CLASS_NAME, "description")
    DATE = (By.CLASS_NAME, "date")
    TRANSACTION_AMOUNT = (By.CLASS_NAME, "transaction-amount")
    AMOUNT = (By.CLASS_NAME, "amount")
    
    # No transactions section
    NO_TRANSACTIONS = (By.CLASS_NAME, "no-transactions")
    
    # Select account prompt
    SELECT_ACCOUNT_PROMPT = (By.CLASS_NAME, "select-account-prompt")
    
    # Error and loading elements
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    LOADING = (By.CLASS_NAME, "loading")
    
    # Navigation elements
    NAV_LINK = (By.CLASS_NAME, "nav-link")
    
    # Text elements
    TRANSACTION_TITLE = (By.TAG_NAME, "h1")
    WELCOME_MESSAGE = (By.CSS_SELECTOR, ".user-info span")
    SELECT_ACCOUNT_TITLE = (By.XPATH, "//h3[contains(text(), 'Select Account to View Transactions')]")
    ACCOUNT_SUMMARY_TITLE = (By.XPATH, "//h3[contains(text(), 'Account Summary')]")
    RECENT_TRANSACTIONS_TITLE = (By.XPATH, "//h3[contains(text(), 'Recent Transactions')]")
    
    def __init__(self, driver, wait):
        super().__init__(driver, wait)
    
    def is_transaction_history_page_loaded(self):
        """Check if transaction history page is loaded"""
        return self.is_element_visible(self.TRANSACTION_HISTORY_CONTAINER)
    
    def get_transaction_title(self):
        """Get the transaction history page title"""
        return self.get_element_text(self.TRANSACTION_TITLE)
    
    def get_welcome_message(self):
        """Get the welcome message"""
        return self.get_element_text(self.WELCOME_MESSAGE)
    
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
        if self.is_element_visible(self.ACCOUNTS_LIST):
            account_items = self.driver.find_elements(*self.ACCOUNT_ITEM)
            for item in account_items:
                account_info = item.find_element(*self.ACCOUNT_INFO)
                account_number = account_info.find_element(By.TAG_NAME, "h4").text
                account_holder = account_info.find_elements(By.TAG_NAME, "p")[0].text
                balance = account_info.find_element(*self.BALANCE).text
                
                is_selected = "selected" in item.get_attribute("class")
                
                accounts.append({
                    'account_number': account_number,
                    'account_holder': account_holder,
                    'balance': balance,
                    'is_selected': is_selected
                })
        return accounts
    
    def get_accounts_count(self):
        """Get count of accounts"""
        if self.is_element_visible(self.ACCOUNTS_LIST):
            account_items = self.driver.find_elements(*self.ACCOUNT_ITEM)
            return len(account_items)
        return 0
    
    def click_account(self, account_number):
        """Click on specific account to view transactions"""
        account_items = self.driver.find_elements(*self.ACCOUNT_ITEM)
        for item in account_items:
            account_info = item.find_element(*self.ACCOUNT_INFO)
            item_account_number = account_info.find_element(By.TAG_NAME, "h4").text
            if item_account_number == f"Account #{account_number}":
                item.click()
                break
    
    def is_account_selected(self, account_number):
        """Check if specific account is selected"""
        account_items = self.driver.find_elements(*self.ACCOUNT_ITEM)
        for item in account_items:
            account_info = item.find_element(*self.ACCOUNT_INFO)
            item_account_number = account_info.find_element(By.TAG_NAME, "h4").text
            if item_account_number == f"Account #{account_number}":
                return "selected" in item.get_attribute("class")
        return False
    
    def is_transaction_details_visible(self):
        """Check if transaction details section is visible"""
        return self.is_element_visible(self.TRANSACTION_DETAILS)
    
    def get_account_summary(self):
        """Get account summary information"""
        if self.is_element_visible(self.ACCOUNT_SUMMARY):
            summary_info = self.driver.find_element(*self.SUMMARY_INFO)
            summary_text = summary_info.text
            return summary_text
        return None
    
    def get_account_summary_details(self):
        """Get detailed account summary"""
        summary_details = {}
        if self.is_element_visible(self.ACCOUNT_SUMMARY):
            summary_info = self.driver.find_element(*self.SUMMARY_INFO)
            paragraphs = summary_info.find_elements(By.TAG_NAME, "p")
            for p in paragraphs:
                text = p.text
                if "Account Number:" in text:
                    summary_details['account_number'] = text.split(":")[1].strip()
                elif "Account Holder:" in text:
                    summary_details['account_holder'] = text.split(":")[1].strip()
                elif "Current Balance:" in text:
                    summary_details['current_balance'] = text.split(":")[1].strip()
        return summary_details
    
    def get_transactions_list(self):
        """Get list of transactions"""
        transactions = []
        if self.is_element_visible(self.TRANSACTIONS_LIST):
            transaction_items = self.driver.find_elements(*self.TRANSACTION_ITEM)
            for item in transaction_items:
                transaction_info = item.find_element(*self.TRANSACTION_INFO)
                transaction_type = transaction_info.find_element(*self.TRANSACTION_TYPE)
                type_badge = transaction_type.find_element(*self.TYPE_BADGE)
                transaction_type_text = type_badge.text
                
                transaction_details = transaction_info.find_element(*self.TRANSACTION_DETAILS_INFO)
                description = transaction_details.find_element(*self.DESCRIPTION).text
                date = transaction_details.find_element(*self.DATE).text
                
                transaction_amount = item.find_element(*self.TRANSACTION_AMOUNT)
                amount = transaction_amount.find_element(*self.AMOUNT).text
                
                transactions.append({
                    'type': transaction_type_text,
                    'description': description,
                    'date': date,
                    'amount': amount
                })
        return transactions
    
    def get_transactions_count(self):
        """Get count of transactions"""
        if self.is_element_visible(self.TRANSACTIONS_LIST):
            transaction_items = self.driver.find_elements(*self.TRANSACTION_ITEM)
            return len(transaction_items)
        return 0
    
    def is_no_transactions_displayed(self):
        """Check if no transactions message is displayed"""
        return self.is_element_visible(self.NO_TRANSACTIONS)
    
    def get_no_transactions_message(self):
        """Get no transactions message"""
        if self.is_no_transactions_displayed():
            return self.get_element_text(self.NO_TRANSACTIONS)
        return None
    
    def is_select_account_prompt_displayed(self):
        """Check if select account prompt is displayed"""
        return self.is_element_visible(self.SELECT_ACCOUNT_PROMPT)
    
    def get_select_account_prompt_message(self):
        """Get select account prompt message"""
        if self.is_select_account_prompt_displayed():
            return self.get_element_text(self.SELECT_ACCOUNT_PROMPT)
        return None
    
    def is_error_message_displayed(self):
        """Check if error message is displayed"""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_error_message(self):
        """Get error message if present"""
        if self.is_error_message_displayed():
            return self.get_element_text(self.ERROR_MESSAGE)
        return None
    
    def is_loading_displayed(self):
        """Check if loading is displayed"""
        return self.is_element_visible(self.LOADING)
    
    def wait_for_transaction_history_to_load(self):
        """Wait for transaction history page to load completely"""
        self.wait_for_visible(self.TRANSACTION_HISTORY_CONTAINER)
        self.wait_for_visible(self.ACCOUNT_SELECTION)
    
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
    
    def get_transaction_by_type(self, transaction_type):
        """Get transactions by type"""
        transactions = self.get_transactions_list()
        return [t for t in transactions if t['type'].lower() == transaction_type.lower()]
    
    def get_deposit_transactions(self):
        """Get all deposit transactions"""
        return self.get_transaction_by_type('Deposit')
    
    def get_withdrawal_transactions(self):
        """Get all withdrawal transactions"""
        return self.get_transaction_by_type('Withdrawal')
    
    def get_transaction_amounts(self):
        """Get all transaction amounts"""
        transactions = self.get_transactions_list()
        return [t['amount'] for t in transactions]
    
    def get_transaction_descriptions(self):
        """Get all transaction descriptions"""
        transactions = self.get_transactions_list()
        return [t['description'] for t in transactions]
    
    def get_transaction_dates(self):
        """Get all transaction dates"""
        transactions = self.get_transactions_list()
        return [t['date'] for t in transactions]
    
    def is_transaction_type_badge_visible(self, transaction_type):
        """Check if specific transaction type badge is visible"""
        try:
            type_badge = (By.XPATH, f"//span[@class='type-badge {transaction_type.lower()}']")
            return self.is_element_visible(type_badge)
        except:
            return False
    
    def get_transaction_amount_by_type(self, transaction_type):
        """Get transaction amounts by type"""
        transactions = self.get_transaction_by_type(transaction_type)
        return [t['amount'] for t in transactions]
    
    def click_create_account_link(self):
        """Click create account link in no accounts section"""
        create_link = (By.XPATH, "//a[contains(text(), 'Create an account')]")
        self.click_element(create_link)
    
    def get_account_balance_from_summary(self):
        """Get account balance from summary"""
        summary_details = self.get_account_summary_details()
        return summary_details.get('current_balance', None)
    
    def get_account_number_from_summary(self):
        """Get account number from summary"""
        summary_details = self.get_account_summary_details()
        return summary_details.get('account_number', None)
    
    def get_account_holder_from_summary(self):
        """Get account holder from summary"""
        summary_details = self.get_account_summary_details()
        return summary_details.get('account_holder', None)