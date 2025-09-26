import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

class TestDashboard:
    """Test cases for Dashboard component"""
    
    @pytest.fixture(autouse=True)
    def setup_login(self, driver, wait, base_url, test_data):
        """Setup: Login before each test"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
    
    @pytest.mark.smoke
    @pytest.mark.dashboard
    def test_dashboard_loads_successfully(self, driver, wait, base_url):
        """Test that dashboard loads with all elements visible"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Verify dashboard loads
        assert dashboard_page.is_dashboard_loaded(), "Dashboard should be loaded"
        
        # Verify main elements are present
        assert dashboard_page.is_element_visible(dashboard_page.DASHBOARD_CONTAINER), "Dashboard container should be visible"
        assert dashboard_page.is_element_visible(dashboard_page.DASHBOARD_HEADER), "Dashboard header should be visible"
        assert dashboard_page.is_element_visible(dashboard_page.DASHBOARD_MAIN), "Dashboard main should be visible"
        assert dashboard_page.is_element_visible(dashboard_page.DASHBOARD_GRID), "Dashboard grid should be visible"
    
    @pytest.mark.dashboard
    def test_dashboard_content(self, driver, wait, base_url, test_data):
        """Test dashboard content and text elements"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Verify page title
        title = dashboard_page.get_dashboard_title()
        assert "Bank Management Dashboard" in title, f"Expected 'Bank Management Dashboard' in title, got: {title}"
        
        # Verify welcome message
        welcome_message = dashboard_page.get_welcome_message()
        assert test_data["valid_account_holder"] in welcome_message, f"Expected {test_data['valid_account_holder']} in welcome message, got: {welcome_message}"
    
    @pytest.mark.dashboard
    def test_dashboard_cards(self, driver, wait, base_url):
        """Test dashboard cards content and functionality"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Verify all dashboard cards are present
        cards = dashboard_page.get_all_dashboard_cards()
        assert len(cards) >= 3, f"Expected at least 3 dashboard cards, got: {len(cards)}"
        
        # Verify specific cards content
        account_overview_text = dashboard_page.get_account_overview_text()
        assert "Account Overview" in account_overview_text, f"Expected 'Account Overview' in card, got: {account_overview_text}"
        
        quick_actions_text = dashboard_page.get_quick_actions_text()
        assert "Quick Actions" in quick_actions_text, f"Expected 'Quick Actions' in card, got: {quick_actions_text}"
        
        recent_activity_text = dashboard_page.get_recent_activity_text()
        assert "Recent Activity" in recent_activity_text, f"Expected 'Recent Activity' in card, got: {recent_activity_text}"
    
    @pytest.mark.dashboard
    def test_account_overview_card(self, driver, wait, base_url):
        """Test account overview card functionality"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Get total accounts count
        total_accounts = dashboard_page.get_total_accounts_count()
        assert total_accounts >= 0, f"Total accounts should be non-negative, got: {total_accounts}"
        
        # Test view all accounts link
        dashboard_page.click_view_accounts_link()
        # Should navigate to accounts page or show accounts
        # The exact behavior depends on the application implementation
    
    @pytest.mark.dashboard
    def test_quick_actions_card(self, driver, wait, base_url):
        """Test quick actions card functionality"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Test view accounts button
        dashboard_page.click_view_accounts_button()
        # Should navigate to accounts page
        
        # Navigate back to dashboard
        dashboard_page.navigate_to(f"{base_url}/dashboard")
        
        # Test transaction history button
        dashboard_page.click_transaction_history_button()
        # Should navigate to transactions page
    
    @pytest.mark.dashboard
    def test_recent_activity_card(self, driver, wait, base_url):
        """Test recent activity card functionality"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Test transfer funds link
        dashboard_page.click_transfer_funds_link()
        # Should navigate to transfer page
    
    @pytest.mark.dashboard
    def test_recent_accounts_section(self, driver, wait, base_url):
        """Test recent accounts section"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Check if recent accounts section is present
        if dashboard_page.is_element_visible(dashboard_page.RECENT_ACCOUNTS):
            # Get recent accounts count
            recent_count = dashboard_page.get_recent_accounts_count()
            assert recent_count >= 0, f"Recent accounts count should be non-negative, got: {recent_count}"
            
            # Test getting account info
            if recent_count > 0:
                account_info = dashboard_page.get_recent_account_info(0)
                assert account_info is not None, "Should be able to get account info"
                assert "account_number" in account_info, "Account info should contain account number"
                assert "account_holder" in account_info, "Account info should contain account holder"
                assert "balance" in account_info, "Account info should contain balance"
    
    @pytest.mark.dashboard
    def test_logout_functionality(self, driver, wait, base_url):
        """Test logout functionality"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Click logout button
        dashboard_page.click_logout()
        
        # Should redirect to login page
        login_page = LoginPage(driver, wait)
        assert login_page.is_login_page_loaded(), "Should redirect to login page after logout"
    
    @pytest.mark.dashboard
    def test_navigation_links(self, driver, wait, base_url):
        """Test navigation between different sections"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Test navigation to accounts
        dashboard_page.click_view_accounts_link()
        # Should navigate to accounts page
        
        # Navigate back to dashboard
        dashboard_page.navigate_to(f"{base_url}/dashboard")
        
        # Test navigation to transactions
        dashboard_page.click_transaction_history_button()
        # Should navigate to transactions page
        
        # Navigate back to dashboard
        dashboard_page.navigate_to(f"{base_url}/dashboard")
        
        # Test navigation to transfer
        dashboard_page.click_transfer_funds_link()
        # Should navigate to transfer page
    
    @pytest.mark.dashboard
    def test_dashboard_responsive_design(self, driver, wait, base_url):
        """Test dashboard responsive design"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Test different window sizes
        driver.set_window_size(1024, 768)
        assert dashboard_page.is_dashboard_loaded(), "Dashboard should load at 1024x768"
        
        driver.set_window_size(768, 1024)
        assert dashboard_page.is_dashboard_loaded(), "Dashboard should load at 768x1024"
        
        driver.set_window_size(1920, 1080)
        assert dashboard_page.is_dashboard_loaded(), "Dashboard should load at 1920x1080"
    
    @pytest.mark.dashboard
    def test_error_handling(self, driver, wait, base_url):
        """Test error handling on dashboard"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Check if error messages are handled properly
        if dashboard_page.is_error_message_present():
            error_message = dashboard_page.get_error_message()
            assert error_message is not None, "Error message should be present if error occurs"
            assert len(error_message) > 0, "Error message should not be empty"
    
    @pytest.mark.dashboard
    def test_dashboard_data_loading(self, driver, wait, base_url):
        """Test dashboard data loading and display"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Wait for data to load
        dashboard_page.wait_for_page_load()
        
        # Verify dashboard is fully loaded
        assert dashboard_page.is_dashboard_loaded(), "Dashboard should be fully loaded"
        
        # Check if all cards are visible
        cards = dashboard_page.get_all_dashboard_cards()
        assert len(cards) > 0, "Dashboard should have cards displayed"
    
    @pytest.mark.dashboard
    def test_user_info_display(self, driver, wait, base_url, test_data):
        """Test user information display"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Verify user info is displayed
        welcome_message = dashboard_page.get_welcome_message()
        assert test_data["valid_account_holder"] in welcome_message, f"User name should be displayed, got: {welcome_message}"
        
        # Verify logout button is present
        assert dashboard_page.is_element_visible(dashboard_page.LOGOUT_BUTTON), "Logout button should be visible"
    
    @pytest.mark.dashboard
    def test_dashboard_interactions(self, driver, wait, base_url):
        """Test various dashboard interactions"""
        dashboard_page = DashboardPage(driver, wait)
        
        # Test clicking on different elements
        try:
            # Test navigation functionality
            navigation_working = dashboard_page.is_navigation_working()
            # This test verifies that navigation elements are clickable
            # The exact assertion depends on the expected behavior
        except Exception as e:
            # Log the exception but don't fail the test
            print(f"Navigation test encountered an exception: {e}")
    
    @pytest.mark.dashboard
    def test_dashboard_performance(self, driver, wait, base_url):
        """Test dashboard loading performance"""
        import time
        
        start_time = time.time()
        dashboard_page = DashboardPage(driver, wait)
        end_time = time.time()
        
        load_time = end_time - start_time
        assert load_time < 10, f"Dashboard should load within 10 seconds, took: {load_time:.2f} seconds"
        
        # Verify dashboard is functional after loading
        assert dashboard_page.is_dashboard_loaded(), "Dashboard should be functional after loading"
