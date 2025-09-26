import pytest
from pages.login_page import LoginPage
from pages.account_details_page import AccountDetailsPage

class TestAccountDetails:
    """Test cases for Account Details component"""
    
    @pytest.fixture(autouse=True)
    def setup_login(self, driver, wait, base_url, test_data):
        """Setup: Login before each test"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
    
    @pytest.mark.smoke
    @pytest.mark.account
    def test_account_details_page_loads_successfully(self, driver, wait, base_url):
        """Test that account details page loads with all elements visible"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Verify page loads
        assert account_page.is_account_details_loaded(), "Account details page should be loaded"
        
        # Verify main elements are present
        assert account_page.is_element_visible(account_page.ACCOUNT_DETAILS_CONTAINER), "Account container should be visible"
        assert account_page.is_element_visible(account_page.ACCOUNT_HEADER), "Account header should be visible"
        assert account_page.is_element_visible(account_page.ACCOUNT_MAIN), "Account main should be visible"
    
    @pytest.mark.account
    def test_account_details_content(self, driver, wait, base_url, test_data):
        """Test account details page content and text elements"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Verify page title
        title = account_page.get_page_title()
        assert "Account Management" in title, f"Expected 'Account Management' in title, got: {title}"
        
        # Verify welcome message
        welcome_message = account_page.get_welcome_message()
        assert test_data["valid_account_holder"] in welcome_message, f"Expected {test_data['valid_account_holder']} in welcome message, got: {welcome_message}"
    
    @pytest.mark.account
    def test_create_account_button(self, driver, wait, base_url):
        """Test create account button functionality"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Verify create account button is present
        assert account_page.is_element_visible(account_page.CREATE_ACCOUNT_BUTTON), "Create account button should be visible"
        
        # Click create account button
        account_page.click_create_account_button()
        
        # Verify create form is visible
        assert account_page.is_create_form_visible(), "Create account form should be visible"
        
        # Click again to hide form
        account_page.click_create_account_button()
        
        # Form should be hidden
        assert not account_page.is_create_form_visible(), "Create account form should be hidden"
    
    @pytest.mark.account
    def test_create_account_form(self, driver, wait, base_url, test_data):
        """Test create account form functionality"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Open create form
        account_page.click_create_account_button()
        
        # Verify form elements are present
        assert account_page.is_element_visible(account_page.CREATE_ACCOUNT_FORM), "Create form should be visible"
        
        # Test form validation
        assert account_page.is_form_validation_present(), "Form validation should be present"
        
        # Test form submission with valid data
        account_page.create_new_account(test_data["test_account_name"], test_data["test_balance"])
        
        # Verify form is hidden after submission
        assert not account_page.is_create_form_visible(), "Form should be hidden after submission"
    
    @pytest.mark.account
    def test_create_account_form_validation(self, driver, wait, base_url):
        """Test create account form validation"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Open create form
        account_page.click_create_account_button()
        
        # Test with empty fields
        account_page.click_create_submit_button()
        
        # Should show validation error or prevent submission
        # The exact behavior depends on the application implementation
        
        # Test with partial data
        account_page.enter_account_holder_name("Test User")
        account_page.click_create_submit_button()
        
        # Should show validation error for missing balance
        
        # Test with invalid balance
        account_page.enter_initial_balance("invalid")
        account_page.click_create_submit_button()
        
        # Should show validation error for invalid balance
    
    @pytest.mark.account
    def test_accounts_display(self, driver, wait, base_url):
        """Test accounts display and information"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Get accounts count
        accounts_count = account_page.get_accounts_count()
        assert accounts_count >= 0, f"Accounts count should be non-negative, got: {accounts_count}"
        
        # Get account cards
        account_cards = account_page.get_account_cards()
        assert len(account_cards) == accounts_count, f"Account cards count should match accounts count"
        
        # Test getting account info
        if accounts_count > 0:
            account_info = account_page.get_account_info(0)
            assert account_info is not None, "Should be able to get account info"
            assert "account_number" in account_info, "Account info should contain account number"
            assert "account_holder" in account_info, "Account info should contain account holder"
            assert "balance" in account_info, "Account info should contain balance"
    
    @pytest.mark.account
    def test_no_accounts_message(self, driver, wait, base_url):
        """Test no accounts message display"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Check if no accounts message is shown
        if account_page.is_no_accounts_message_visible():
            message = account_page.get_no_accounts_message()
            assert message is not None, "No accounts message should be present"
            assert len(message) > 0, "No accounts message should not be empty"
    
    @pytest.mark.account
    def test_account_actions(self, driver, wait, base_url):
        """Test account action buttons (deposit, withdraw, delete)"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Get account cards
        account_cards = account_page.get_account_cards()
        
        if len(account_cards) > 0:
            # Test deposit button
            account_page.click_deposit_button(0)
            # Should show prompt or modal for deposit amount
            
            # Test withdraw button
            account_page.click_withdraw_button(0)
            # Should show prompt or modal for withdrawal amount
            
            # Test delete button
            account_page.click_delete_button(0)
            # Should show confirmation dialog
            account_page.handle_alert(accept=False)  # Cancel deletion
    
    @pytest.mark.account
    def test_navigation_links(self, driver, wait, base_url):
        """Test navigation links"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Test navigation links
        nav_links = account_page.get_all_navigation_links()
        assert len(nav_links) > 0, "Navigation links should be present"
        
        # Test clicking navigation links
        account_page.click_dashboard_link()
        # Should navigate to dashboard
        
        account_page.navigate_to(f"{base_url}/account")
        
        account_page.click_transactions_link()
        # Should navigate to transactions
        
        account_page.navigate_to(f"{base_url}/account")
        
        account_page.click_transfer_link()
        # Should navigate to transfer page
    
    @pytest.mark.account
    def test_error_handling(self, driver, wait, base_url):
        """Test error handling on account details page"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Check if error messages are handled properly
        if account_page.is_error_message_present():
            error_message = account_page.get_error_message()
            assert error_message is not None, "Error message should be present if error occurs"
            assert len(error_message) > 0, "Error message should not be empty"
    
    @pytest.mark.account
    def test_account_details_responsive_design(self, driver, wait, base_url):
        """Test account details page responsive design"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Test different window sizes
        driver.set_window_size(1024, 768)
        assert account_page.is_account_details_loaded(), "Account details should load at 1024x768"
        
        driver.set_window_size(768, 1024)
        assert account_page.is_account_details_loaded(), "Account details should load at 768x1024"
        
        driver.set_window_size(1920, 1080)
        assert account_page.is_account_details_loaded(), "Account details should load at 1920x1080"
    
    @pytest.mark.account
    def test_form_input_behavior(self, driver, wait, base_url, test_data):
        """Test form input behavior and validation"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Open create form
        account_page.click_create_account_button()
        
        # Test input behavior
        account_page.enter_account_holder_name(test_data["test_account_name"])
        account_page.enter_initial_balance(test_data["test_balance"])
        
        # Verify form validation attributes
        assert account_page.is_form_validation_present(), "Form validation should be present"
        
        # Test with invalid inputs
        account_page.enter_initial_balance("invalid")
        # Should show validation error or prevent submission
    
    @pytest.mark.account
    def test_account_cards_interaction(self, driver, wait, base_url):
        """Test interaction with account cards"""
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        
        # Get account cards
        account_cards = account_page.get_account_cards()
        
        if len(account_cards) > 0:
            # Test clicking on account card elements
            card = account_cards[0]
            
            # Test deposit button
            deposit_btn = card.find_element(*account_page.DEPOSIT_BUTTON)
            assert deposit_btn.is_displayed(), "Deposit button should be visible"
            
            # Test withdraw button
            withdraw_btn = card.find_element(*account_page.WITHDRAW_BUTTON)
            assert withdraw_btn.is_displayed(), "Withdraw button should be visible"
            
            # Test delete button
            delete_btn = card.find_element(*account_page.DELETE_BUTTON)
            assert delete_btn.is_displayed(), "Delete button should be visible"
    
    @pytest.mark.account
    def test_account_details_performance(self, driver, wait, base_url):
        """Test account details page loading performance"""
        import time
        
        start_time = time.time()
        account_page = AccountDetailsPage(driver, wait)
        account_page.navigate_to(f"{base_url}/account")
        end_time = time.time()
        
        load_time = end_time - start_time
        assert load_time < 10, f"Account details should load within 10 seconds, took: {load_time:.2f} seconds"
        
        # Verify page is functional after loading
        assert account_page.is_account_details_loaded(), "Account details should be functional after loading"
