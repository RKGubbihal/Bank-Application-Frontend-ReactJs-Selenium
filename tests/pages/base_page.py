from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time

class BasePage:
    """Base page class with common functionality"""
    
    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait
        self.actions = ActionChains(driver)
    
    def navigate_to(self, url):
        """Navigate to a specific URL"""
        self.driver.get(url)
        time.sleep(2)  # Allow page to load
    
    def wait_for_element(self, locator, timeout=20):
        """Wait for element to be present and visible"""
        return self.wait.until(EC.presence_of_element_located(locator))
    
    def wait_for_clickable(self, locator, timeout=20):
        """Wait for element to be clickable"""
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_visible(self, locator, timeout=20):
        """Wait for element to be visible"""
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def click_element(self, locator):
        """Click on an element"""
        element = self.wait_for_clickable(locator)
        element.click()
        time.sleep(1)
    
    def send_keys_to_element(self, locator, text):
        """Send keys to an element"""
        element = self.wait_for_clickable(locator)
        element.clear()
        element.send_keys(text)
        time.sleep(0.5)
    
    def get_element_text(self, locator):
        """Get text from an element"""
        element = self.wait_for_visible(locator)
        return element.text
    
    def get_element_attribute(self, locator, attribute):
        """Get attribute value from an element"""
        element = self.wait_for_visible(locator)
        return element.get_attribute(attribute)
    
    def is_element_present(self, locator):
        """Check if element is present"""
        try:
            self.driver.find_element(*locator)
            return True
        except:
            return False
    
    def is_element_visible(self, locator):
        """Check if element is visible"""
        try:
            element = self.driver.find_element(*locator)
            return element.is_displayed()
        except:
            return False
    
    def scroll_to_element(self, locator):
        """Scroll to an element"""
        element = self.wait_for_visible(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(1)
    
    def take_screenshot(self, filename):
        """Take a screenshot"""
        self.driver.save_screenshot(f"screenshots/{filename}")
    
    def wait_for_page_load(self):
        """Wait for page to load completely"""
        self.wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")
        time.sleep(2)
