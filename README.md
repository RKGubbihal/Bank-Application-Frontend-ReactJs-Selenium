# Bank Management System - Selenium Test Suite

This directory contains comprehensive Selenium test cases for the Bank Management System React application.

## 📁 Project Structure

```
Frontend ReactJs Selenium/
├── tests/
│   ├── pages/                 # Page Object Model classes
│   │   ├── base_page.py      # Base page with common functionality
│   │   ├── login_page.py     # Login page object
│   │   ├── dashboard_page.py # Dashboard page object
│   │   ├── account_details_page.py # Account details page object
│   │   ├── transfer_page.py  # Transfer page object
│   │   └── transaction_history_page.py # Transaction history page object
│   ├── test_login.py         # Login component tests
│   ├── test_dashboard.py     # Dashboard component tests
│   ├── test_account_details.py # Account details component tests
│   ├── test_transfer.py      # Transfer component tests
│   └── test_transaction_history.py # Transaction history component tests
├── conftest.py              # Pytest configuration and fixtures
├── pytest.ini              # Pytest settings
├── requirements.txt         # Python dependencies
├── run_tests.py            # Test runner script
└── README.md               # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Chrome browser (for Chrome WebDriver)
- React application running on `http://localhost:3000`

### Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the React application:**
   ```bash
   cd ../Frontend ReactJs
   npm start
   ```

3. **Run tests:**
   ```bash
   python run_tests.py --install-deps
   ```

## 🧪 Test Categories

### Test Markers

- `@pytest.mark.smoke` - Critical functionality tests
- `@pytest.mark.regression` - Full regression test suite
- `@pytest.mark.login` - Login functionality tests
- `@pytest.mark.dashboard` - Dashboard functionality tests
- `@pytest.mark.account` - Account management tests
- `@pytest.mark.transfer` - Fund transfer tests
- `@pytest.mark.transaction` - Transaction history tests
- `@pytest.mark.ui` - UI element tests
- `@pytest.mark.api` - API functionality tests

### Test Components Covered

1. **Login Component**
   - Page loading and element visibility
   - Form validation and input behavior
   - Successful login flow
   - Error handling
   - Input field validation

2. **Dashboard Component**
   - Dashboard loading and content
   - Navigation functionality
   - Account overview cards
   - Quick actions
   - Recent accounts display
   - Logout functionality

3. **Account Details Component**
   - Account listing and display
   - Create account functionality
   - Account actions (deposit, withdraw, delete)
   - Form validation
   - Navigation links

4. **Transfer Component**
   - Transfer form functionality
   - Account selection dropdowns
   - Amount input validation
   - Transfer process
   - Error handling
   - Insufficient accounts scenario

5. **Transaction History Component**
   - Account selection
   - Transaction display
   - Account summary
   - Navigation functionality
   - Data validation

## 🎯 Running Tests

### Basic Usage

```bash
# Run all tests
python run_tests.py

# Run with verbose output
python run_tests.py --verbose

# Install dependencies and run tests
python run_tests.py --install-deps
```

### Running Specific Test Categories

```bash
# Run smoke tests only
python run_tests.py --type smoke

# Run login tests only
python run_tests.py --type login

# Run dashboard tests only
python run_tests.py --type dashboard

# Run account management tests
python run_tests.py --type account

# Run transfer tests
python run_tests.py --type transfer

# Run transaction history tests
python run_tests.py --type transaction
```

### Parallel Execution

```bash
# Run tests in parallel (4 workers)
python run_tests.py --parallel 4
```

### Direct Pytest Usage

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_login.py

# Run tests with specific marker
pytest -m smoke

# Run tests with verbose output
pytest -v

# Run tests and generate HTML report
pytest --html=reports/report.html --self-contained-html
```

## 📊 Test Reports

### HTML Reports
- Location: `reports/report_YYYYMMDD_HHMMSS.html`
- Contains detailed test results with screenshots
- Self-contained HTML file for easy sharing

### Allure Reports
- Location: `reports/allure-results/`
- Generate Allure report: `allure serve reports/allure-results`

### Screenshots
- Location: `screenshots/`
- Captured on test failures
- Useful for debugging

## 🔧 Configuration

### Browser Configuration
- Default: Chrome
- Headless mode available (uncomment in `conftest.py`)
- Window size: 1920x1080 (configurable)

### Test Data
- Test data is configured in `conftest.py`
- Modify `test_data` fixture for different test scenarios

### Timeouts
- Implicit wait: 10 seconds
- Explicit wait: 20 seconds
- Test timeout: 300 seconds

## 🐛 Debugging

### Common Issues

1. **ChromeDriver issues:**
   - WebDriver Manager handles automatic driver installation
   - Ensure Chrome browser is installed

2. **Application not running:**
   - Ensure React app is running on `http://localhost:3000`
   - Check application logs for errors

3. **Test failures:**
   - Check screenshots in `screenshots/` directory
   - Review HTML reports for detailed failure information
   - Verify application state before test execution

### Debug Mode

```bash
# Run with debug output
python run_tests.py --verbose

# Run single test file
pytest tests/test_login.py -v

# Run specific test method
pytest tests/test_login.py::TestLogin::test_successful_login -v
```

## 📈 Best Practices

### Test Organization
- Each component has its own test file
- Page Object Model pattern for maintainability
- Clear test method naming
- Proper test data management

### Test Reliability
- Explicit waits for element visibility
- Proper error handling
- Screenshot capture on failures
- Clean test setup and teardown

### Performance
- Parallel test execution support
- Efficient element locators
- Minimal test data setup
- Quick test execution

## 🔄 Continuous Integration

### GitHub Actions Example

```yaml
name: Selenium Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    - name: Run tests
      run: python run_tests.py --type smoke
```

## 📝 Test Maintenance

### Adding New Tests
1. Create test method in appropriate test file
2. Add appropriate markers (`@pytest.mark.*`)
3. Use Page Object Model for element interactions
4. Follow naming conventions

### Updating Page Objects
1. Update locators in page object files
2. Add new methods for new functionality
3. Maintain backward compatibility
4. Update corresponding tests

## 🤝 Contributing

1. Follow existing code structure
2. Add proper documentation
3. Include test cases for new features
4. Update this README for significant changes
5. Ensure all tests pass before submitting

## 📞 Support

For issues or questions:
1. Check test reports and screenshots
2. Review application logs
3. Verify test environment setup
4. Check browser compatibility

---

**Note:** Ensure the React application is running on `http://localhost:3000` before executing tests.
