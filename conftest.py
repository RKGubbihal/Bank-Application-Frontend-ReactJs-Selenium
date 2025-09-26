import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time

@pytest.fixture(scope="session")
def driver():
    """Setup Chrome WebDriver with optimal settings"""
    chrome_options = Options()
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    # Uncomment for headless mode
    # chrome_options.add_argument("--headless")
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(10)
    
    yield driver
    driver.quit()

@pytest.fixture
def wait(driver):
    """WebDriverWait instance"""
    return WebDriverWait(driver, 20)

@pytest.fixture
def base_url():
    """Base URL for the application"""
    return "http://localhost:3000"

@pytest.fixture
def test_data():
    """Test data for various test scenarios"""
    return {
        "valid_account_number": "123456789",
        "valid_account_holder": "John Doe",
        "invalid_account_number": "",
        "invalid_account_holder": "",
        "test_amount": "100.00",
        "test_account_name": "Test Account",
        "test_balance": "1000.00"
    }
