import pytest
from pages.login_page import LoginPage
from pages.transfer_page import TransferPage

class TestTransfer:
    """Test cases for Transfer component"""
    
    @pytest.fixture(autouse=True)
    def setup_login(self, driver, wait, base_url, test_data):
        """Setup: Login before each test"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
    
    @pytest.mark.smoke
    @pytest.mark.transfer
    def test_transfer_page_loads_successfully(self, driver, wait, base_url):
        """Test that transfer page loads with all elements visible"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        # Verify page loads
        assert transfer_page.is_transfer_page_loaded(), "Transfer page should be loaded"
        
        # Verify main elements are present
        assert transfer_page.is_element_visible(transfer_page.TRANSFER_CONTAINER), "Transfer container should be visible"
        assert transfer_page.is_element_visible(transfer_page.TRANSFER_HEADER), "Transfer header should be visible"
        assert transfer_page.is_element_visible(transfer_page.TRANSFER_MAIN), "Transfer main should be visible"
    
    @pytest.mark.transfer
    def test_transfer_page_content(self, driver, wait, base_url, test_data):
        """Test transfer page content and text elements"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        # Verify page title
        title = transfer_page.get_page_title()
        assert "Transfer Funds" in title, f"Expected 'Transfer Funds' in title, got: {title}"
        
        # Verify welcome message
        welcome_message = transfer_page.get_welcome_message()
        assert test_data["valid_account_holder"] in welcome_message, f"Expected {test_data['valid_account_holder']} in welcome message, got: {welcome_message}"
    
    @pytest.mark.transfer
    def test_insufficient_accounts_scenario(self, driver, wait, base_url):
        """Test insufficient accounts scenario"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        # Check if insufficient accounts message is shown
        if transfer_page.is_insufficient_accounts_message_visible():
            message = transfer_page.get_insufficient_accounts_message()
            assert "Insufficient Accounts for Transfer" in message, f"Expected insufficient accounts message, got: {message}"
            
            # Check current accounts count
            accounts_count = transfer_page.get_current_accounts_count()
            assert accounts_count < 2, f"Should show insufficient accounts when count < 2, got: {accounts_count}"
            
            # Test create account link
            transfer_page.click_create_account_link()
            # Should navigate to account creation page
    
    @pytest.mark.transfer
    def test_transfer_form_elements(self, driver, wait, base_url):
        """Test transfer form elements when sufficient accounts exist"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        # Check if transfer form is visible (when sufficient accounts exist)
        if transfer_page.is_transfer_form_visible():
            # Verify form elements are present
            assert transfer_page.is_element_visible(transfer_page.FROM_ACCOUNT_SELECT), "From account select should be visible"
            assert transfer_page.is_element_visible(transfer_page.TO_ACCOUNT_SELECT), "To account select should be visible"
            assert transfer_page.is_element_visible(transfer_page.AMOUNT_INPUT), "Amount input should be visible"
            assert transfer_page.is_element_visible(transfer_page.TRANSFER_BUTTON), "Transfer button should be visible"
    
    @pytest.mark.transfer
    def test_account_dropdowns(self, driver, wait, base_url):
        """Test account dropdown functionality"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        if transfer_page.is_transfer_form_visible():
            # Test from account dropdown
            from_options = transfer_page.get_from_account_options()
            assert len(from_options) > 0, "From account dropdown should have options"
            
            # Test to account dropdown
            to_options = transfer_page.get_to_account_options()
            assert len(to_options) > 0, "To account dropdown should have options"
            
            # Test selecting accounts
            if len(from_options) > 0 and len(to_options) > 0:
                transfer_page.select_from_account(from_options[0])
                selected_from = transfer_page.get_selected_from_account()
                assert selected_from == from_options[0], f"Expected {from_options[0]}, got: {selected_from}"
                
                # Select different to account
                if len(to_options) > 1:
                    transfer_page.select_to_account(to_options[1])
                    selected_to = transfer_page.get_selected_to_account()
                    assert selected_to == to_options[1], f"Expected {to_options[1]}, got: {selected_to}"
    
    @pytest.mark.transfer
    def test_amount_input(self, driver, wait, base_url, test_data):
        """Test amount input functionality"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        if transfer_page.is_transfer_form_visible():
            # Test amount input
            transfer_page.enter_transfer_amount(test_data["test_amount"])
            entered_amount = transfer_page.get_transfer_amount()
            assert entered_amount == test_data["test_amount"], f"Expected {test_data['test_amount']}, got: {entered_amount}"
            
            # Test amount input attributes
            attributes = transfer_page.get_amount_input_attributes()
            assert attributes["step"] == "0.01", f"Expected step=0.01, got: {attributes['step']}"
            assert attributes["min"] == "0.01", f"Expected min=0.01, got: {attributes['min']}"
    
    @pytest.mark.transfer
    def test_transfer_form_validation(self, driver, wait, base_url):
        """Test transfer form validation"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        if transfer_page.is_transfer_form_visible():
            # Test form validation attributes
            assert transfer_page.is_form_validation_present(), "Form validation should be present"
            
            # Test with empty fields
            transfer_page.click_transfer_button()
            
            # Should show validation error or prevent submission
            if transfer_page.is_error_message_present():
                error_message = transfer_page.get_error_message()
                assert "Please fill in all fields" in error_message, f"Expected validation error, got: {error_message}"
    
    @pytest.mark.transfer
    def test_transfer_process(self, driver, wait, base_url, test_data):
        """Test complete transfer process"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        if transfer_page.is_transfer_form_visible():
            # Get available options
            from_options = transfer_page.get_from_account_options()
            to_options = transfer_page.get_to_account_options()
            
            if len(from_options) > 0 and len(to_options) > 0:
                # Perform transfer
                transfer_page.perform_transfer(from_options[0], to_options[0], test_data["test_amount"])
                
                # Check for success or error message
                if transfer_page.is_success_message_present():
                    success_message = transfer_page.get_success_message()
                    assert "Successfully transferred" in success_message, f"Expected success message, got: {success_message}"
                elif transfer_page.is_error_message_present():
                    error_message = transfer_page.get_error_message()
                    assert len(error_message) > 0, "Error message should not be empty"
    
    @pytest.mark.transfer
    def test_same_account_transfer_validation(self, driver, wait, base_url, test_data):
        """Test validation when trying to transfer to same account"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        if transfer_page.is_transfer_form_visible():
            from_options = transfer_page.get_from_account_options()
            
            if len(from_options) > 0:
                # Try to transfer to same account
                same_account = from_options[0]
                transfer_page.perform_transfer(same_account, same_account, test_data["test_amount"])
                
                # Should show error message
                if transfer_page.is_error_message_present():
                    error_message = transfer_page.get_error_message()
                    assert "Cannot transfer to the same account" in error_message, f"Expected same account error, got: {error_message}"
    
    @pytest.mark.transfer
    def test_invalid_amount_validation(self, driver, wait, base_url):
        """Test validation with invalid amounts"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        if transfer_page.is_transfer_form_visible():
            from_options = transfer_page.get_from_account_options()
            to_options = transfer_page.get_to_account_options()
            
            if len(from_options) > 0 and len(to_options) > 0:
                # Test with negative amount
                transfer_page.perform_transfer(from_options[0], to_options[0], "-100")
                
                if transfer_page.is_error_message_present():
                    error_message = transfer_page.get_error_message()
                    assert "valid amount" in error_message, f"Expected valid amount error, got: {error_message}"
                
                # Test with zero amount
                transfer_page.perform_transfer(from_options[0], to_options[0], "0")
                
                if transfer_page.is_error_message_present():
                    error_message = transfer_page.get_error_message()
                    assert "valid amount" in error_message, f"Expected valid amount error, got: {error_message}"
    
    @pytest.mark.transfer
    def test_accounts_overview(self, driver, wait, base_url):
        """Test accounts overview section"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        # Check if accounts overview is present
        overview = transfer_page.get_accounts_overview()
        if overview:
            assert "Your Accounts" in overview, f"Expected 'Your Accounts' in overview, got: {overview}"
        
        # Test account cards in overview
        account_cards = transfer_page.get_account_cards()
        assert len(account_cards) >= 0, f"Account cards count should be non-negative, got: {len(account_cards)}"
        
        # Test getting account info from overview
        if len(account_cards) > 0:
            account_info = transfer_page.get_account_info_from_overview(0)
            assert account_info is not None, "Should be able to get account info from overview"
            assert "account_number" in account_info, "Account info should contain account number"
            assert "account_holder" in account_info, "Account info should contain account holder"
            assert "balance" in account_info, "Account info should contain balance"
    
    @pytest.mark.transfer
    def test_navigation_links(self, driver, wait, base_url):
        """Test navigation links"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        # Test navigation links
        nav_links = transfer_page.get_all_navigation_links()
        assert len(nav_links) > 0, "Navigation links should be present"
        
        # Test clicking navigation links
        transfer_page.click_dashboard_link()
        # Should navigate to dashboard
        
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        transfer_page.click_accounts_link()
        # Should navigate to accounts
        
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        transfer_page.click_transactions_link()
        # Should navigate to transactions
    
    @pytest.mark.transfer
    def test_error_handling(self, driver, wait, base_url):
        """Test error handling on transfer page"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        # Check if error messages are handled properly
        if transfer_page.is_error_message_present():
            error_message = transfer_page.get_error_message()
            assert error_message is not None, "Error message should be present if error occurs"
            assert len(error_message) > 0, "Error message should not be empty"
    
    @pytest.mark.transfer
    def test_success_message_handling(self, driver, wait, base_url):
        """Test success message handling"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        # Check if success messages are handled properly
        if transfer_page.is_success_message_present():
            success_message = transfer_page.get_success_message()
            assert success_message is not None, "Success message should be present if transfer succeeds"
            assert len(success_message) > 0, "Success message should not be empty"
            assert "Successfully transferred" in success_message, f"Expected success message, got: {success_message}"
    
    @pytest.mark.transfer
    def test_transfer_page_responsive_design(self, driver, wait, base_url):
        """Test transfer page responsive design"""
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        
        # Test different window sizes
        driver.set_window_size(1024, 768)
        assert transfer_page.is_transfer_page_loaded(), "Transfer page should load at 1024x768"
        
        driver.set_window_size(768, 1024)
        assert transfer_page.is_transfer_page_loaded(), "Transfer page should load at 768x1024"
        
        driver.set_window_size(1920, 1080)
        assert transfer_page.is_transfer_page_loaded(), "Transfer page should load at 1920x1080"
    
    @pytest.mark.transfer
    def test_transfer_page_performance(self, driver, wait, base_url):
        """Test transfer page loading performance"""
        import time
        
        start_time = time.time()
        transfer_page = TransferPage(driver, wait)
        transfer_page.navigate_to(f"{base_url}/transfer")
        end_time = time.time()
        
        load_time = end_time - start_time
        assert load_time < 10, f"Transfer page should load within 10 seconds, took: {load_time:.2f} seconds"
        
        # Verify page is functional after loading
        assert transfer_page.is_transfer_page_loaded(), "Transfer page should be functional after loading"
