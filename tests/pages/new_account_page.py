from selenium.webdriver.common.by import By
from .base_page import BasePage

class NewAccountPage(BasePage):
    """Page Object Model for New Account Page"""
    
    # Locators
    NEW_ACCOUNT_CONTAINER = (By.CLASS_NAME, "new-account-container")
    NEW_ACCOUNT_HEADER = (By.CLASS_NAME, "new-account-header")
    NEW_ACCOUNT_MAIN = (By.CLASS_NAME, "new-account-main")
    NEW_ACCOUNT_CARD = (By.CLASS_NAME, "new-account-card")
    USER_INFO = (By.CLASS_NAME, "user-info")
    LOGOUT_BUTTON = (By.CLASS_NAME, "logout-button")
    
    # Form elements
    NEW_ACCOUNT_FORM = (By.CLASS_NAME, "new-account-form")
    FORM_SECTION = (By.CLASS_NAME, "form-section")
    FORM_ROW = (By.CLASS_NAME, "form-row")
    FORM_GROUP = (By.CLASS_NAME, "form-group")
    
    # Personal Information fields
    ACCOUNT_HOLDER_NAME_INPUT = (By.ID, "accountHolderName")
    EMAIL_INPUT = (By.ID, "email")
    PHONE_INPUT = (By.ID, "phone")
    DATE_OF_BIRTH_INPUT = (By.ID, "dateOfBirth")
    ADDRESS_TEXTAREA = (By.ID, "address")
    SSN_INPUT = (By.ID, "ssn")
    
    # Account Details fields
    ACCOUNT_TYPE_SELECT = (By.ID, "accountType")
    INITIAL_DEPOSIT_INPUT = (By.ID, "initialDeposit")
    
    # Form labels
    ACCOUNT_HOLDER_LABEL = (By.CSS_SELECTOR, "label[for='accountHolderName']")
    EMAIL_LABEL = (By.CSS_SELECTOR, "label[for='email']")
    PHONE_LABEL = (By.CSS_SELECTOR, "label[for='phone']")
    DATE_OF_BIRTH_LABEL = (By.CSS_SELECTOR, "label[for='dateOfBirth']")
    ADDRESS_LABEL = (By.CSS_SELECTOR, "label[for='address']")
    SSN_LABEL = (By.CSS_SELECTOR, "label[for='ssn']")
    ACCOUNT_TYPE_LABEL = (By.CSS_SELECTOR, "label[for='accountType']")
    INITIAL_DEPOSIT_LABEL = (By.CSS_SELECTOR, "label[for='initialDeposit']")
    
    # Form buttons
    CANCEL_BUTTON = (By.CLASS_NAME, "cancel-button")
    SUBMIT_BUTTON = (By.CLASS_NAME, "submit-button")
    
    # Error and success messages
    ERROR_MESSAGE = (By.CLASS_NAME, "error-message")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "success-message")
    
    # Loading elements
    LOADING_SPINNER = (By.CLASS_NAME, "loading")
    
    # Text elements
    NEW_ACCOUNT_TITLE = (By.TAG_NAME, "h1")
    WELCOME_MESSAGE = (By.CSS_SELECTOR, ".user-info span")
    CARD_HEADER_TITLE = (By.XPATH, "//h2[contains(text(), 'Account Application Form')]")
    CARD_HEADER_DESCRIPTION = (By.XPATH, "//p[contains(text(), 'Please fill in all the required information')]")
    
    # Section titles
    PERSONAL_INFO_TITLE = (By.XPATH, "//h3[contains(text(), 'Personal Information')]")
    ACCOUNT_DETAILS_TITLE = (By.XPATH, "//h3[contains(text(), 'Account Details')]")
    
    def __init__(self, driver, wait):
        super().__init__(driver, wait)
    
    def is_new_account_page_loaded(self):
        """Check if new account page is loaded"""
        return self.is_element_visible(self.NEW_ACCOUNT_CONTAINER)
    
    def get_new_account_title(self):
        """Get the new account page title"""
        return self.get_element_text(self.NEW_ACCOUNT_TITLE)
    
    def get_welcome_message(self):
        """Get the welcome message"""
        return self.get_element_text(self.WELCOME_MESSAGE)
    
    def get_card_header_title(self):
        """Get card header title"""
        return self.get_element_text(self.CARD_HEADER_TITLE)
    
    def get_card_header_description(self):
        """Get card header description"""
        return self.get_element_text(self.CARD_HEADER_DESCRIPTION)
    
    def get_personal_info_title(self):
        """Get personal information section title"""
        return self.get_element_text(self.PERSONAL_INFO_TITLE)
    
    def get_account_details_title(self):
        """Get account details section title"""
        return self.get_element_text(self.ACCOUNT_DETAILS_TITLE)
    
    def click_logout_button(self):
        """Click logout button"""
        self.click_element(self.LOGOUT_BUTTON)
    
    def is_logout_button_visible(self):
        """Check if logout button is visible"""
        return self.is_element_visible(self.LOGOUT_BUTTON)
    
    # Personal Information fields
    def enter_account_holder_name(self, name):
        """Enter account holder name"""
        self.send_keys_to_element(self.ACCOUNT_HOLDER_NAME_INPUT, name)
    
    def enter_email(self, email):
        """Enter email address"""
        self.send_keys_to_element(self.EMAIL_INPUT, email)
    
    def enter_phone(self, phone):
        """Enter phone number"""
        self.send_keys_to_element(self.PHONE_INPUT, phone)
    
    def enter_date_of_birth(self, date):
        """Enter date of birth"""
        self.send_keys_to_element(self.DATE_OF_BIRTH_INPUT, date)
    
    def enter_address(self, address):
        """Enter address"""
        self.send_keys_to_element(self.ADDRESS_TEXTAREA, address)
    
    def enter_ssn(self, ssn):
        """Enter SSN"""
        self.send_keys_to_element(self.SSN_INPUT, ssn)
    
    # Account Details fields
    def select_account_type(self, account_type):
        """Select account type"""
        select_element = self.wait_for_clickable(self.ACCOUNT_TYPE_SELECT)
        select_element.click()
        option = (By.XPATH, f"//option[@value='{account_type}']")
        self.click_element(option)
    
    def enter_initial_deposit(self, amount):
        """Enter initial deposit amount"""
        self.send_keys_to_element(self.INITIAL_DEPOSIT_INPUT, amount)
    
    # Form actions
    def click_cancel_button(self):
        """Click cancel button"""
        self.click_element(self.CANCEL_BUTTON)
    
    def click_submit_button(self):
        """Click submit button"""
        self.click_element(self.SUBMIT_BUTTON)
    
    def is_submit_button_enabled(self):
        """Check if submit button is enabled"""
        button = self.driver.find_element(*self.SUBMIT_BUTTON)
        return button.is_enabled()
    
    def get_submit_button_text(self):
        """Get submit button text"""
        return self.get_element_text(self.SUBMIT_BUTTON)
    
    # Get field values
    def get_account_holder_name_value(self):
        """Get account holder name input value"""
        return self.get_element_attribute(self.ACCOUNT_HOLDER_NAME_INPUT, "value")
    
    def get_email_value(self):
        """Get email input value"""
        return self.get_element_attribute(self.EMAIL_INPUT, "value")
    
    def get_phone_value(self):
        """Get phone input value"""
        return self.get_element_attribute(self.PHONE_INPUT, "value")
    
    def get_date_of_birth_value(self):
        """Get date of birth input value"""
        return self.get_element_attribute(self.DATE_OF_BIRTH_INPUT, "value")
    
    def get_address_value(self):
        """Get address textarea value"""
        return self.get_element_attribute(self.ADDRESS_TEXTAREA, "value")
    
    def get_ssn_value(self):
        """Get SSN input value"""
        return self.get_element_attribute(self.SSN_INPUT, "value")
    
    def get_selected_account_type(self):
        """Get selected account type"""
        select_element = self.driver.find_element(*self.ACCOUNT_TYPE_SELECT)
        return select_element.get_attribute('value')
    
    def get_initial_deposit_value(self):
        """Get initial deposit input value"""
        return self.get_element_attribute(self.INITIAL_DEPOSIT_INPUT, "value")
    
    # Get field attributes
    def get_field_attributes(self, field_locator):
        """Get attributes for a specific field"""
        field = self.driver.find_element(*field_locator)
        return {
            'type': field.get_attribute('type'),
            'required': field.get_attribute('required'),
            'placeholder': field.get_attribute('placeholder'),
            'maxlength': field.get_attribute('maxlength'),
            'min': field.get_attribute('min'),
            'step': field.get_attribute('step')
        }
    
    def get_account_holder_attributes(self):
        """Get account holder name field attributes"""
        return self.get_field_attributes(self.ACCOUNT_HOLDER_NAME_INPUT)
    
    def get_email_attributes(self):
        """Get email field attributes"""
        return self.get_field_attributes(self.EMAIL_INPUT)
    
    def get_phone_attributes(self):
        """Get phone field attributes"""
        return self.get_field_attributes(self.PHONE_INPUT)
    
    def get_date_of_birth_attributes(self):
        """Get date of birth field attributes"""
        return self.get_field_attributes(self.DATE_OF_BIRTH_INPUT)
    
    def get_address_attributes(self):
        """Get address field attributes"""
        return self.get_field_attributes(self.ADDRESS_TEXTAREA)
    
    def get_ssn_attributes(self):
        """Get SSN field attributes"""
        return self.get_field_attributes(self.SSN_INPUT)
    
    def get_initial_deposit_attributes(self):
        """Get initial deposit field attributes"""
        return self.get_field_attributes(self.INITIAL_DEPOSIT_INPUT)
    
    # Get account type options
    def get_account_type_options(self):
        """Get all account type options"""
        select_element = self.driver.find_element(*self.ACCOUNT_TYPE_SELECT)
        options = select_element.find_elements(By.TAG_NAME, "option")
        return [option.text for option in options]
    
    def get_account_type_values(self):
        """Get all account type values"""
        select_element = self.driver.find_element(*self.ACCOUNT_TYPE_SELECT)
        options = select_element.find_elements(By.TAG_NAME, "option")
        return [option.get_attribute('value') for option in options]
    
    # Error and success messages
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
        """Check if loading spinner is displayed"""
        return self.is_element_visible(self.LOADING_SPINNER)
    
    def wait_for_new_account_to_load(self):
        """Wait for new account page to load completely"""
        self.wait_for_visible(self.NEW_ACCOUNT_CONTAINER)
        self.wait_for_visible(self.NEW_ACCOUNT_FORM)
    
    # Form validation
    def get_required_fields(self):
        """Get list of required fields"""
        required_fields = []
        fields = [
            (self.ACCOUNT_HOLDER_NAME_INPUT, "Account Holder Name"),
            (self.EMAIL_INPUT, "Email"),
            (self.INITIAL_DEPOSIT_INPUT, "Initial Deposit")
        ]
        
        for field_locator, field_name in fields:
            field = self.driver.find_element(*field_locator)
            if field.get_attribute('required') is not None:
                required_fields.append(field_name)
        
        return required_fields
    
    def get_field_labels(self):
        """Get all field labels"""
        labels = {}
        label_mappings = [
            (self.ACCOUNT_HOLDER_LABEL, "Account Holder Name"),
            (self.EMAIL_LABEL, "Email"),
            (self.PHONE_LABEL, "Phone"),
            (self.DATE_OF_BIRTH_LABEL, "Date of Birth"),
            (self.ADDRESS_LABEL, "Address"),
            (self.SSN_LABEL, "SSN"),
            (self.ACCOUNT_TYPE_LABEL, "Account Type"),
            (self.INITIAL_DEPOSIT_LABEL, "Initial Deposit")
        ]
        
        for label_locator, field_name in label_mappings:
            try:
                label_text = self.get_element_text(label_locator)
                labels[field_name] = label_text
            except:
                labels[field_name] = None
        
        return labels
    
    # Complete form submission
    def fill_complete_form(self, form_data):
        """Fill complete form with provided data"""
        # Personal Information
        if 'account_holder_name' in form_data:
            self.enter_account_holder_name(form_data['account_holder_name'])
        if 'email' in form_data:
            self.enter_email(form_data['email'])
        if 'phone' in form_data:
            self.enter_phone(form_data['phone'])
        if 'date_of_birth' in form_data:
            self.enter_date_of_birth(form_data['date_of_birth'])
        if 'address' in form_data:
            self.enter_address(form_data['address'])
        if 'ssn' in form_data:
            self.enter_ssn(form_data['ssn'])
        
        # Account Details
        if 'account_type' in form_data:
            self.select_account_type(form_data['account_type'])
        if 'initial_deposit' in form_data:
            self.enter_initial_deposit(form_data['initial_deposit'])
    
    def submit_form(self):
        """Submit the form"""
        self.click_submit_button()
    
    def clear_all_fields(self):
        """Clear all form fields"""
        fields = [
            self.ACCOUNT_HOLDER_NAME_INPUT,
            self.EMAIL_INPUT,
            self.PHONE_INPUT,
            self.DATE_OF_BIRTH_INPUT,
            self.ADDRESS_TEXTAREA,
            self.SSN_INPUT,
            self.INITIAL_DEPOSIT_INPUT
        ]
        
        for field_locator in fields:
            try:
                field = self.driver.find_element(*field_locator)
                field.clear()
            except:
                pass
        
        # Reset account type to default
        self.select_account_type('Savings')
    
    def get_form_validation_summary(self):
        """Get form validation summary"""
        validation = {
            'required_fields': self.get_required_fields(),
            'field_attributes': {
                'account_holder': self.get_account_holder_attributes(),
                'email': self.get_email_attributes(),
                'phone': self.get_phone_attributes(),
                'date_of_birth': self.get_date_of_birth_attributes(),
                'address': self.get_address_attributes(),
                'ssn': self.get_ssn_attributes(),
                'initial_deposit': self.get_initial_deposit_attributes()
            },
            'account_types': self.get_account_type_options(),
            'labels': self.get_field_labels()
        }
        return validation

