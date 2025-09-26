from selenium.webdriver.common.by import By
from .base_page import BasePage

class DashboardPage(BasePage):
    """Page Object Model for Dashboard Page"""
    
    # Locators
    DASHBOARD_CONTAINER = (By.CLASS_NAME, "dashboard-container")
    DASHBOARD_HEADER = (By.CLASS_NAME, "dashboard-header")
    DASHBOARD_MAIN = (By.CLASS_NAME, "dashboard-main")
    DASHBOARD_GRID = (By.CLASS_NAME, "dashboard-grid")
    DASHBOARD_CARD = (By.CLASS_NAME, "dashboard-card")
    USER_INFO = (By.CLASS_NAME, "user-info")
    LOGOUT_BUTTON = (By.CLASS_NAME, "logout-button")
    HEADER_CONTENT = (By.CLASS_NAME, "header-content")
    
    # Navigation elements
    NAV_LINK = (By.CLASS_NAME, "nav-link")
    CARD_LINK = (By.CLASS_NAME, "card-link")
    ACTION_BUTTON = (By.CLASS_NAME, "action-button")
    
    # Dashboard specific elements
    ACCOUNT_OVERVIEW_CARD = (By.XPATH, "//div[contains(@class, 'dashboard-card') and .//h3[contains(text(), 'Account Overview')]]")
    QUICK_ACTIONS_CARD = (By.XPATH, "//div[contains(@class, 'dashboard-card') and .//h3[contains(text(), 'Quick Actions')]]")
    RECENT_ACTIVITY_CARD = (By.XPATH, "//div[contains(@class, 'dashboard-card') and .//h3[contains(text(), 'Recent Activity')]]")
    
    # Account related elements
    RECENT_ACCOUNTS = (By.CLASS_NAME, "recent-accounts")
    ACCOUNTS_LIST = (By.CLASS_NAME, "accounts-list")
    ACCOUNT_ITEM = (By.CLASS_NAME, "account-item")
    ACCOUNT_INFO = (By.CLASS_NAME, "account-info")
    BALANCE = (By.CLASS_NAME, "balance")
    
    # Error and loading elements
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    LOADING_SPINNER = (By.CLASS_NAME, "loading")
    
    # Text elements
    DASHBOARD_TITLE = (By.TAG_NAME, "h1")
    WELCOME_MESSAGE = (By.CSS_SELECTOR, ".user-info span")
    TOTAL_ACCOUNTS = (By.XPATH, "//p[contains(text(), 'Total Accounts:')]")
    
    def __init__(self, driver, wait):
        super().__init__(driver, wait)
    
    def is_dashboard_loaded(self):
        """Check if dashboard page is loaded"""
        return self.is_element_visible(self.DASHBOARD_CONTAINER)
    
    def get_dashboard_title(self):
        """Get the dashboard title"""
        return self.get_element_text(self.DASHBOARD_TITLE)
    
    def get_welcome_message(self):
        """Get the welcome message"""
        return self.get_element_text(self.WELCOME_MESSAGE)
    
    def get_total_accounts_count(self):
        """Get the total accounts count"""
        total_accounts_text = self.get_element_text(self.TOTAL_ACCOUNTS)
        # Extract number from text like "Total Accounts: 5"
        return int(total_accounts_text.split(":")[1].strip())
    
    def click_logout_button(self):
        """Click logout button"""
        self.click_element(self.LOGOUT_BUTTON)
    
    def is_logout_button_visible(self):
        """Check if logout button is visible"""
        return self.is_element_visible(self.LOGOUT_BUTTON)
    
    def get_account_overview_card(self):
        """Get account overview card"""
        return self.wait_for_visible(self.ACCOUNT_OVERVIEW_CARD)
    
    def get_quick_actions_card(self):
        """Get quick actions card"""
        return self.wait_for_visible(self.QUICK_ACTIONS_CARD)
    
    def get_recent_activity_card(self):
        """Get recent activity card"""
        return self.wait_for_visible(self.RECENT_ACTIVITY_CARD)
    
    def click_view_all_accounts_link(self):
        """Click 'View All Accounts' link"""
        view_accounts_link = (By.XPATH, "//a[contains(text(), 'View All Accounts')]")
        self.click_element(view_accounts_link)
    
    def click_create_new_account_link(self):
        """Click 'Create New Account' link"""
        create_account_link = (By.XPATH, "//a[contains(text(), 'Create New Account')]")
        self.click_element(create_account_link)
    
    def click_transaction_history_link(self):
        """Click 'Transaction History' link"""
        transaction_link = (By.XPATH, "//a[contains(text(), 'Transaction History')]")
        self.click_element(transaction_link)
    
    def click_transfer_funds_link(self):
        """Click 'Transfer Funds' link"""
        transfer_link = (By.XPATH, "//a[contains(text(), 'Transfer Funds')]")
        self.click_element(transfer_link)
    
    def get_recent_accounts_count(self):
        """Get count of recent accounts displayed"""
        if self.is_element_visible(self.RECENT_ACCOUNTS):
            account_items = self.driver.find_elements(*self.ACCOUNT_ITEM)
            return len(account_items)
        return 0
    
    def get_recent_accounts_list(self):
        """Get list of recent accounts"""
        accounts = []
        if self.is_element_visible(self.RECENT_ACCOUNTS):
            account_items = self.driver.find_elements(*self.ACCOUNT_ITEM)
            for item in account_items:
                account_info = item.find_element(*self.ACCOUNT_INFO)
                account_number = account_info.find_element(By.TAG_NAME, "h4").text
                account_holder = account_info.find_elements(By.TAG_NAME, "p")[0].text
                balance = account_info.find_element(*self.BALANCE).text
                accounts.append({
                    'account_number': account_number,
                    'account_holder': account_holder,
                    'balance': balance
                })
        return accounts
    
    def is_error_message_displayed(self):
        """Check if error message is displayed"""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def get_error_message(self):
        """Get error message if present"""
        if self.is_error_message_displayed():
            return self.get_element_text(self.ERROR_MESSAGE)
        return None
    
    def is_loading_displayed(self):
        """Check if loading spinner is displayed"""
        return self.is_element_visible(self.LOADING_SPINNER)
    
    def wait_for_dashboard_to_load(self):
        """Wait for dashboard to load completely"""
        self.wait_for_visible(self.DASHBOARD_CONTAINER)
        self.wait_for_visible(self.DASHBOARD_GRID)
    
    def get_all_dashboard_cards(self):
        """Get all dashboard cards"""
        return self.driver.find_elements(*self.DASHBOARD_CARD)
    
    def get_card_title(self, card_element):
        """Get title of a specific card"""
        return card_element.find_element(By.TAG_NAME, "h3").text
    
    def get_card_content(self, card_element):
        """Get content of a specific card"""
        return card_element.find_elements(By.TAG_NAME, "p")
    
    def click_navigation_link(self, link_text):
        """Click navigation link by text"""
        nav_link = (By.XPATH, f"//a[contains(text(), '{link_text}')]")
        self.click_element(nav_link)
    
    def is_navigation_visible(self):
        """Check if navigation is visible"""
        return self.is_element_visible(self.NAV_LINK)
    
    def get_navigation_links(self):
        """Get all navigation links"""
        return self.driver.find_elements(*self.NAV_LINK)
    
    def get_quick_actions_buttons(self):
        """Get all quick action buttons"""
        return self.driver.find_elements(*self.ACTION_BUTTON)
    
    def click_quick_action_button(self, button_text):
        """Click quick action button by text"""
        action_button = (By.XPATH, f"//button[contains(text(), '{button_text}')]")
        self.click_element(action_button)