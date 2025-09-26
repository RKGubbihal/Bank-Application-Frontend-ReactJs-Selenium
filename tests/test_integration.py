import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.account_details_page import AccountDetailsPage
from pages.transfer_page import TransferPage
from pages.transaction_history_page import TransactionHistoryPage

class TestIntegration:
    """Integration tests for complete user workflows"""
    
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_complete_user_workflow(self, driver, wait, base_url, test_data):
        """Test complete user workflow from login to transaction history"""
        
        # Step 1: Login
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Step 2: Verify Dashboard
        dashboard_page = DashboardPage(driver, wait)
        assert dashboard_page.is_dashboard_loaded(), "Dashboard should load after login"
        
        # Step 3: Navigate to Account Details
        dashboard_page.click_view_accounts_link()
        
        account_page = AccountDetailsPage(driver, wait)
        assert account_page.is_account_details_loaded(), "Account details should load"
        
        # Step 4: Create a new account
        account_page.create_new_account(test_data["test_account_name"], test_data["test_balance"])
        
        # Step 5: Navigate to Transfer
        account_page.click_transfer_link()
        
        transfer_page = TransferPage(driver, wait)
        assert transfer_page.is_transfer_page_loaded(), "Transfer page should load"
        
        # Step 6: Perform transfer if sufficient accounts
        if transfer_page.is_transfer_form_visible():
            from_options = transfer_page.get_from_account_options()
            to_options = transfer_page.get_to_account_options()
            
            if len(from_options) > 0 and len(to_options) > 0:
                transfer_page.perform_transfer(from_options[0], to_options[0], "50.00")
        
        # Step 7: Navigate to Transaction History
        transfer_page.click_transactions_link()
        
        transaction_page = TransactionHistoryPage(driver, wait)
        assert transaction_page.is_transaction_history_loaded(), "Transaction history should load"
        
        # Step 8: View transactions
        account_count = transaction_page.get_account_count()
        if account_count > 0:
            transaction_page.click_account(0)
            assert transaction_page.is_transaction_details_visible(), "Transaction details should be visible"
        
        # Step 9: Logout
        transaction_page.click_dashboard_link()
        dashboard_page.click_logout()
        assert login_page.is_login_page_loaded(), "Should return to login page after logout"
    
    @pytest.mark.regression
    def test_navigation_flow(self, driver, wait, base_url, test_data):
        """Test navigation between all pages"""
        
        # Login
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Test navigation from Dashboard
        dashboard_page = DashboardPage(driver, wait)
        
        # Dashboard -> Account Details
        dashboard_page.click_view_accounts_link()
        account_page = AccountDetailsPage(driver, wait)
        assert account_page.is_account_details_loaded(), "Should navigate to account details"
        
        # Account Details -> Dashboard
        account_page.click_dashboard_link()
        assert dashboard_page.is_dashboard_loaded(), "Should navigate back to dashboard"
        
        # Dashboard -> Transfer
        dashboard_page.click_transfer_funds_link()
        transfer_page = TransferPage(driver, wait)
        assert transfer_page.is_transfer_page_loaded(), "Should navigate to transfer page"
        
        # Transfer -> Dashboard
        transfer_page.click_dashboard_link()
        assert dashboard_page.is_dashboard_loaded(), "Should navigate back to dashboard"
        
        # Dashboard -> Transaction History
        dashboard_page.click_transaction_history_button()
        transaction_page = TransactionHistoryPage(driver, wait)
        assert transaction_page.is_transaction_history_loaded(), "Should navigate to transaction history"
        
        # Transaction History -> Dashboard
        transaction_page.click_dashboard_link()
        assert dashboard_page.is_dashboard_loaded(), "Should navigate back to dashboard"
    
    @pytest.mark.regression
    def test_cross_page_data_consistency(self, driver, wait, base_url, test_data):
        """Test data consistency across different pages"""
        
        # Login
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Get account count from Dashboard
        dashboard_page = DashboardPage(driver, wait)
        dashboard_accounts = dashboard_page.get_total_accounts_count()
        
        # Navigate to Account Details and verify consistency
        dashboard_page.click_view_accounts_link()
        account_page = AccountDetailsPage(driver, wait)
        account_details_count = account_page.get_accounts_count()
        
        # Account counts should be consistent
        assert dashboard_accounts == account_details_count, f"Account counts should match: Dashboard={dashboard_accounts}, Account Details={account_details_count}"
        
        # Navigate to Transfer and verify account options
        account_page.click_transfer_link()
        transfer_page = TransferPage(driver, wait)
        
        if transfer_page.is_transfer_form_visible():
            from_options = transfer_page.get_from_account_options()
            to_options = transfer_page.get_to_account_options()
            
            # Should have same number of accounts in transfer dropdowns
            assert len(from_options) == account_details_count, f"From account options should match account count: {len(from_options)} vs {account_details_count}"
            assert len(to_options) == account_details_count, f"To account options should match account count: {len(to_options)} vs {account_details_count}"
    
    @pytest.mark.regression
    def test_error_handling_across_pages(self, driver, wait, base_url, test_data):
        """Test error handling consistency across pages"""
        
        # Login
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Test error handling on each page
        pages = [
            (DashboardPage, "/dashboard"),
            (AccountDetailsPage, "/account"),
            (TransferPage, "/transfer"),
            (TransactionHistoryPage, "/transactions")
        ]
        
        for page_class, url in pages:
            page = page_class(driver, wait)
            page.navigate_to(f"{base_url}{url}")
            
            # Check if page loads without errors
            if hasattr(page, 'is_dashboard_loaded'):
                assert page.is_dashboard_loaded(), f"Dashboard should load without errors"
            elif hasattr(page, 'is_account_details_loaded'):
                assert page.is_account_details_loaded(), f"Account details should load without errors"
            elif hasattr(page, 'is_transfer_page_loaded'):
                assert page.is_transfer_page_loaded(), f"Transfer page should load without errors"
            elif hasattr(page, 'is_transaction_history_loaded'):
                assert page.is_transaction_history_loaded(), f"Transaction history should load without errors"
            
            # Check for error messages
            if hasattr(page, 'is_error_message_present') and page.is_error_message_present():
                error_message = page.get_error_message()
                assert error_message is not None, f"Error message should be present on {url}"
                assert len(error_message) > 0, f"Error message should not be empty on {url}"
    
    @pytest.mark.regression
    def test_user_session_persistence(self, driver, wait, base_url, test_data):
        """Test user session persistence across page navigation"""
        
        # Login
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Navigate through all pages and verify user info is consistent
        dashboard_page = DashboardPage(driver, wait)
        welcome_message = dashboard_page.get_welcome_message()
        expected_user = test_data["valid_account_holder"]
        assert expected_user in welcome_message, f"User should be logged in: {welcome_message}"
        
        # Navigate to Account Details
        dashboard_page.click_view_accounts_link()
        account_page = AccountDetailsPage(driver, wait)
        account_welcome = account_page.get_welcome_message()
        assert expected_user in account_welcome, f"User should remain logged in on account page: {account_welcome}"
        
        # Navigate to Transfer
        account_page.click_transfer_link()
        transfer_page = TransferPage(driver, wait)
        transfer_welcome = transfer_page.get_welcome_message()
        assert expected_user in transfer_welcome, f"User should remain logged in on transfer page: {transfer_welcome}"
        
        # Navigate to Transaction History
        transfer_page.click_transactions_link()
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_welcome = transaction_page.get_welcome_message()
        assert expected_user in transaction_welcome, f"User should remain logged in on transaction page: {transaction_welcome}"
    
    @pytest.mark.regression
    def test_logout_from_different_pages(self, driver, wait, base_url, test_data):
        """Test logout functionality from different pages"""
        
        # Login
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Test logout from Dashboard
        dashboard_page = DashboardPage(driver, wait)
        dashboard_page.click_logout()
        assert login_page.is_login_page_loaded(), "Should return to login page after logout from dashboard"
        
        # Login again
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Test logout from Account Details
        dashboard_page.click_view_accounts_link()
        account_page = AccountDetailsPage(driver, wait)
        account_page.click_logout()
        assert login_page.is_login_page_loaded(), "Should return to login page after logout from account details"
        
        # Login again
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Test logout from Transfer
        dashboard_page.click_transfer_funds_link()
        transfer_page = TransferPage(driver, wait)
        transfer_page.click_logout()
        assert login_page.is_login_page_loaded(), "Should return to login page after logout from transfer"
        
        # Login again
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Test logout from Transaction History
        dashboard_page.click_transaction_history_button()
        transaction_page = TransactionHistoryPage(driver, wait)
        transaction_page.click_logout()
        assert login_page.is_login_page_loaded(), "Should return to login page after logout from transaction history"
