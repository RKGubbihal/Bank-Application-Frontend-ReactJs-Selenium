import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

class TestLogin:
    """Test cases for Login component"""
    
    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_page_loads_successfully(self, driver, wait, base_url):
        """Test that login page loads with all elements visible"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Verify page loads
        assert login_page.is_login_page_loaded(), "Login page should be loaded"
        
        # Verify all main elements are present
        assert login_page.is_element_visible(login_page.LOGIN_CONTAINER), "Login container should be visible"
        assert login_page.is_element_visible(login_page.LOGIN_CARD), "Login card should be visible"
        assert login_page.is_element_visible(login_page.LOGIN_FORM), "Login form should be visible"
        assert login_page.is_element_visible(login_page.ACCOUNT_NUMBER_INPUT), "Account number input should be visible"
        assert login_page.is_element_visible(login_page.ACCOUNT_HOLDER_INPUT), "Account holder input should be visible"
        assert login_page.is_element_visible(login_page.LOGIN_BUTTON), "Login button should be visible"
    
    @pytest.mark.login
    def test_login_page_content(self, driver, wait, base_url):
        """Test login page content and text elements"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Verify page title
        title = login_page.get_page_title()
        assert "Bank Management System" in title, f"Expected 'Bank Management System' in title, got: {title}"
        
        # Verify welcome text
        welcome_text = login_page.get_welcome_text()
        assert "Welcome to your secure banking portal" in welcome_text, f"Expected welcome text, got: {welcome_text}"
        
        # Verify demo text
        demo_text = login_page.get_demo_text()
        assert "Demo: Use any account number and name" in demo_text, f"Expected demo text, got: {demo_text}"
    
    @pytest.mark.login
    def test_login_form_elements(self, driver, wait, base_url):
        """Test login form input elements"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Test account number input
        account_number_placeholder = login_page.get_account_number_placeholder()
        assert "Enter your account number" in account_number_placeholder, f"Expected placeholder text, got: {account_number_placeholder}"
        
        # Test account holder input
        account_holder_placeholder = login_page.get_account_holder_placeholder()
        assert "Enter your full name" in account_holder_placeholder, f"Expected placeholder text, got: {account_holder_placeholder}"
        
        # Test required field validation
        assert login_page.is_required_field_validation_present(), "Required field validation should be present"
        
        # Test login button is enabled initially
        assert login_page.is_login_button_enabled(), "Login button should be enabled"
    
    @pytest.mark.smoke
    @pytest.mark.login
    def test_successful_login(self, driver, wait, base_url, test_data):
        """Test successful login with valid credentials"""
        login_page = LoginPage(driver, wait)
        dashboard_page = DashboardPage(driver, wait)
        
        login_page.navigate_to(f"{base_url}/login")
        
        # Perform login
        login_page.login(test_data["valid_account_number"], test_data["valid_account_holder"])
        
        # Verify redirect to dashboard
        assert dashboard_page.is_dashboard_loaded(), "Should redirect to dashboard after successful login"
        
        # Verify welcome message contains the account holder name
        welcome_message = dashboard_page.get_welcome_message()
        assert test_data["valid_account_holder"] in welcome_message, f"Expected {test_data['valid_account_holder']} in welcome message, got: {welcome_message}"
    
    @pytest.mark.login
    def test_login_with_empty_fields(self, driver, wait, base_url):
        """Test login with empty fields"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Try to login with empty fields
        login_page.click_login_button()
        
        # Should show validation error or stay on login page
        assert login_page.is_login_page_loaded(), "Should remain on login page with empty fields"
    
    @pytest.mark.login
    def test_login_with_partial_fields(self, driver, wait, base_url, test_data):
        """Test login with only one field filled"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Test with only account number
        login_page.enter_account_number(test_data["valid_account_number"])
        login_page.click_login_button()
        
        # Should show validation error or stay on login page
        assert login_page.is_login_page_loaded(), "Should remain on login page with partial fields"
        
        # Test with only account holder name
        login_page.clear_account_number()
        login_page.enter_account_holder_name(test_data["valid_account_holder"])
        login_page.click_login_button()
        
        # Should show validation error or stay on login page
        assert login_page.is_login_page_loaded(), "Should remain on login page with partial fields"
    
    @pytest.mark.login
    def test_input_field_behavior(self, driver, wait, base_url, test_data):
        """Test input field behavior and data entry"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Test account number input
        login_page.enter_account_number(test_data["valid_account_number"])
        entered_value = login_page.get_account_number_value()
        assert entered_value == test_data["valid_account_number"], f"Expected {test_data['valid_account_number']}, got: {entered_value}"
        
        # Test account holder input
        login_page.enter_account_holder_name(test_data["valid_account_holder"])
        entered_value = login_page.get_account_holder_value()
        assert entered_value == test_data["valid_account_holder"], f"Expected {test_data['valid_account_holder']}, got: {entered_value}"
        
        # Test clearing fields
        login_page.clear_account_number()
        login_page.clear_account_holder()
        
        account_number_value = login_page.get_account_number_value()
        account_holder_value = login_page.get_account_holder_value()
        assert account_number_value == "", f"Account number should be empty, got: {account_number_value}"
        assert account_holder_value == "", f"Account holder should be empty, got: {account_holder_value}"
    
    @pytest.mark.login
    def test_login_with_special_characters(self, driver, wait, base_url):
        """Test login with special characters in input fields"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Test with special characters
        special_account = "123!@#$%^&*()"
        special_name = "Test User!@#$%"
        
        login_page.enter_account_number(special_account)
        login_page.enter_account_holder_name(special_name)
        login_page.click_login_button()
        
        # Should either login successfully or show appropriate error
        # The behavior depends on the application's validation rules
        assert login_page.is_login_page_loaded() or login_page.is_dashboard_loaded(), "Should handle special characters appropriately"
    
    @pytest.mark.login
    def test_login_with_long_inputs(self, driver, wait, base_url):
        """Test login with very long input values"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Test with very long inputs
        long_account = "1" * 100
        long_name = "A" * 100
        
        login_page.enter_account_number(long_account)
        login_page.enter_account_holder_name(long_name)
        login_page.click_login_button()
        
        # Should handle long inputs appropriately
        assert login_page.is_login_page_loaded() or login_page.is_dashboard_loaded(), "Should handle long inputs appropriately"
    
    @pytest.mark.login
    def test_login_button_states(self, driver, wait, base_url, test_data):
        """Test login button states and behavior"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Button should be enabled initially
        assert login_page.is_login_button_enabled(), "Login button should be enabled initially"
        
        # Test button text
        button_text = login_page.get_element_text(login_page.LOGIN_BUTTON)
        assert "Sign In" in button_text, f"Expected 'Sign In' in button text, got: {button_text}"
        
        # Test button behavior after clicking
        login_page.enter_account_number(test_data["valid_account_number"])
        login_page.enter_account_holder_name(test_data["valid_account_holder"])
        login_page.click_login_button()
        
        # Should either redirect or show loading state
        # The exact behavior depends on the application implementation
    
    @pytest.mark.login
    def test_form_validation_attributes(self, driver, wait, base_url):
        """Test form validation attributes"""
        login_page = LoginPage(driver, wait)
        login_page.navigate_to(f"{base_url}/login")
        
        # Check required attributes
        account_number_input = driver.find_element(*login_page.ACCOUNT_NUMBER_INPUT)
        account_holder_input = driver.find_element(*login_page.ACCOUNT_HOLDER_INPUT)
        
        assert account_number_input.get_attribute("required") is not None, "Account number should be required"
        assert account_holder_input.get_attribute("required") is not None, "Account holder should be required"
        
        # Check input types
        assert account_number_input.get_attribute("type") == "text", "Account number should be text input"
        assert account_holder_input.get_attribute("type") == "text", "Account holder should be text input"
