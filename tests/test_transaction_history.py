import pytest
from pages.login_page import LoginPage
from pages.transaction_history_page import TransactionHistoryPage

class TestTransactionHistory:
    """Test cases for Transaction History component"""
    
    @pytest.fixture(autouse=True)
    def setup_login(self, driver, wait, base_url, test_data):
        """Setup: Login before each test"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
    
    @pytest.mark.smoke
    @pytest.mark.transaction
    def test_transaction_history_page_loads_successfully(self, driver, wait, base_url):
        """Test that transaction history page loads with all elements visible"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Verify page loads
        assert transaction_page.is_transaction_history_loaded(), "Transaction history page should be loaded"
        
        # Verify main elements are present
        assert transaction_page.is_element_visible(transaction_page.TRANSACTION_HISTORY_CONTAINER), "Transaction container should be visible"
        assert transaction_page.is_element_visible(transaction_page.TRANSACTION_HEADER), "Transaction header should be visible"
        assert transaction_page.is_element_visible(transaction_page.TRANSACTION_MAIN), "Transaction main should be visible"
    
    @pytest.mark.transaction
    def test_transaction_history_content(self, driver, wait, base_url, test_data):
        """Test transaction history page content and text elements"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Verify page title
        title = transaction_page.get_page_title()
        assert "Transaction History" in title, f"Expected 'Transaction History' in title, got: {title}"
        
        # Verify welcome message
        welcome_message = transaction_page.get_welcome_message()
        assert test_data["valid_account_holder"] in welcome_message, f"Expected {test_data['valid_account_holder']} in welcome message, got: {welcome_message}"
        
        # Verify account selection title
        selection_title = transaction_page.get_account_selection_title()
        assert "Select Account to View Transactions" in selection_title, f"Expected account selection title, got: {selection_title}"
    
    @pytest.mark.transaction
    def test_no_accounts_scenario(self, driver, wait, base_url):
        """Test scenario when no accounts exist"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Check if no accounts message is shown
        if transaction_page.is_no_accounts_message_visible():
            message = transaction_page.get_no_accounts_message()
            assert "No accounts found" in message, f"Expected no accounts message, got: {message}"
            
            # Check for create account link
            create_link = transaction_page.get_create_account_link()
            if create_link:
                assert "Create an account" in create_link, f"Expected create account link, got: {create_link}"
                
                # Test clicking create account link
                transaction_page.click_create_account_link()
                # Should navigate to account creation page
    
    @pytest.mark.transaction
    def test_account_selection(self, driver, wait, base_url):
        """Test account selection functionality"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Get available accounts
        account_count = transaction_page.get_account_count()
        assert account_count >= 0, f"Account count should be non-negative, got: {account_count}"
        
        if account_count > 0:
            # Test getting account info
            account_info = transaction_page.get_account_info(0)
            assert account_info is not None, "Should be able to get account info"
            assert "account_number" in account_info, "Account info should contain account number"
            assert "account_holder" in account_info, "Account info should contain account holder"
            assert "balance" in account_info, "Account info should contain balance"
            
            # Test clicking on account
            transaction_page.click_account(0)
            
            # Verify account is selected
            assert transaction_page.is_account_selected(0), "Account should be selected after clicking"
    
    @pytest.mark.transaction
    def test_transaction_details_display(self, driver, wait, base_url):
        """Test transaction details display after account selection"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Get available accounts
        account_count = transaction_page.get_account_count()
        
        if account_count > 0:
            # Click on first account
            transaction_page.click_account(0)
            
            # Check if transaction details are visible
            if transaction_page.is_transaction_details_visible():
                # Test account summary
                summary_info = transaction_page.get_account_summary_info()
                if summary_info:
                    assert "account_number" in summary_info, "Summary should contain account number"
                    assert "account_holder" in summary_info, "Summary should contain account holder"
                    assert "current_balance" in summary_info, "Summary should contain current balance"
                
                # Test transactions section
                transactions_title = transaction_page.get_transactions_section_title()
                assert "Recent Transactions" in transactions_title, f"Expected transactions title, got: {transactions_title}"
    
    @pytest.mark.transaction
    def test_transactions_list(self, driver, wait, base_url):
        """Test transactions list display"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Get available accounts
        account_count = transaction_page.get_account_count()
        
        if account_count > 0:
            # Click on first account
            transaction_page.click_account(0)
            
            # Check if no transactions message is shown
            if transaction_page.is_no_transactions_message_visible():
                message = transaction_page.get_no_transactions_message()
                assert "No transactions found" in message, f"Expected no transactions message, got: {message}"
            else:
                # Test transactions list
                transaction_count = transaction_page.get_transaction_count()
                assert transaction_count >= 0, f"Transaction count should be non-negative, got: {transaction_count}"
                
                # Test getting transaction info
                if transaction_count > 0:
                    transaction_info = transaction_page.get_transaction_info(0)
                    assert transaction_info is not None, "Should be able to get transaction info"
                    assert "type" in transaction_info, "Transaction info should contain type"
                    assert "description" in transaction_info, "Transaction info should contain description"
                    assert "date" in transaction_info, "Transaction info should contain date"
                    assert "amount" in transaction_info, "Transaction info should contain amount"
    
    @pytest.mark.transaction
    def test_select_account_prompt(self, driver, wait, base_url):
        """Test select account prompt when no account is selected"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Check if select account prompt is visible
        if transaction_page.is_select_account_prompt_visible():
            prompt = transaction_page.get_select_account_prompt()
            assert "Click on an account" in prompt, f"Expected select account prompt, got: {prompt}"
    
    @pytest.mark.transaction
    def test_navigation_links(self, driver, wait, base_url):
        """Test navigation links"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Test navigation links
        nav_links = transaction_page.get_all_navigation_links()
        assert len(nav_links) > 0, "Navigation links should be present"
        
        # Test clicking navigation links
        transaction_page.click_dashboard_link()
        # Should navigate to dashboard
        
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        transaction_page.click_accounts_link()
        # Should navigate to accounts
        
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        transaction_page.click_transfer_link()
        # Should navigate to transfer page
    
    @pytest.mark.transaction
    def test_error_handling(self, driver, wait, base_url):
        """Test error handling on transaction history page"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Check if error messages are handled properly
        if transaction_page.is_error_message_present():
            error_message = transaction_page.get_error_message()
            assert error_message is not None, "Error message should be present if error occurs"
            assert len(error_message) > 0, "Error message should not be empty"
    
    @pytest.mark.transaction
    def test_transaction_history_responsive_design(self, driver, wait, base_url):
        """Test transaction history page responsive design"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Test different window sizes
        driver.set_window_size(1024, 768)
        assert transaction_page.is_transaction_history_loaded(), "Transaction history should load at 1024x768"
        
        driver.set_window_size(768, 1024)
        assert transaction_page.is_transaction_history_loaded(), "Transaction history should load at 768x1024"
        
        driver.set_window_size(1920, 1080)
        assert transaction_page.is_transaction_history_loaded(), "Transaction history should load at 1920x1080"
    
    @pytest.mark.transaction
    def test_transaction_history_performance(self, driver, wait, base_url):
        """Test transaction history page loading performance"""
        import time
        
        start_time = time.time()
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        end_time = time.time()
        
        load_time = end_time - start_time
        assert load_time < 10, f"Transaction history should load within 10 seconds, took: {load_time:.2f} seconds"
        
        # Verify page is functional after loading
        assert transaction_page.is_transaction_history_loaded(), "Transaction history should be functional after loading"
    
    @pytest.mark.transaction
    def test_account_switching(self, driver, wait, base_url):
        """Test switching between different accounts"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Get available accounts
        account_count = transaction_page.get_account_count()
        
        if account_count > 1:
            # Click on first account
            transaction_page.click_account(0)
            assert transaction_page.is_account_selected(0), "First account should be selected"
            
            # Click on second account
            transaction_page.click_account(1)
            assert transaction_page.is_account_selected(1), "Second account should be selected"
            assert not transaction_page.is_account_selected(0), "First account should not be selected"
    
    @pytest.mark.transaction
    def test_transaction_data_validation(self, driver, wait, base_url):
        """Test transaction data validation and format"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Get available accounts
        account_count = transaction_page.get_account_count()
        
        if account_count > 0:
            # Click on first account
            transaction_page.click_account(0)
            
            # Test transaction data format
            transaction_count = transaction_page.get_transaction_count()
            
            if transaction_count > 0:
                transaction_info = transaction_page.get_transaction_info(0)
                
                # Validate transaction type
                assert transaction_info["type"] in ["Deposit", "Withdrawal", "Transfer"], f"Invalid transaction type: {transaction_info['type']}"
                
                # Validate amount format
                amount = transaction_info["amount"]
                assert "$" in amount, f"Amount should contain $ symbol, got: {amount}"
                
                # Validate date format
                date = transaction_info["date"]
                assert len(date) > 0, "Date should not be empty"
    
    @pytest.mark.transaction
    def test_transaction_history_interactions(self, driver, wait, base_url):
        """Test various interactions on transaction history page"""
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.navigate_to(f"{base_url}/transactions")
        
        # Test scrolling to elements
        if transaction_page.is_element_visible(transaction_page.ACCOUNT_SELECTION):
            transaction_page.scroll_to_element(transaction_page.ACCOUNT_SELECTION)
        
        # Test clicking on different elements
        account_count = transaction_page.get_account_count()
        
        if account_count > 0:
            # Test clicking on account items
            for i in range(min(account_count, 3)):  # Test first 3 accounts
                transaction_page.click_account(i)
                assert transaction_page.is_account_selected(i), f"Account {i} should be selected"
