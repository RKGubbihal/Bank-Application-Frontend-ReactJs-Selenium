# Bank Management System Selenium Tests Makefile

.PHONY: help install test test-smoke test-regression test-login test-dashboard test-account test-transfer test-transaction clean reports

# Default target
help:
	@echo "Bank Management System Selenium Tests"
	@echo "===================================="
	@echo ""
	@echo "Available targets:"
	@echo "  install          Install Python dependencies"
	@echo "  test             Run all tests"
	@echo "  test-smoke       Run smoke tests only"
	@echo "  test-regression  Run regression tests only"
	@echo "  test-login       Run login tests only"
	@echo "  test-dashboard   Run dashboard tests only"
	@echo "  test-account     Run account tests only"
	@echo "  test-transfer    Run transfer tests only"
	@echo "  test-transaction Run transaction tests only"
	@echo "  test-parallel    Run tests in parallel"
	@echo "  clean            Clean test artifacts"
	@echo "  reports          Generate test reports"
	@echo "  setup            Setup test environment"

# Install dependencies
install:
	@echo "Installing Python dependencies..."
	pip install -r requirements.txt
	@echo "✅ Dependencies installed successfully!"

# Setup test environment
setup: install
	@echo "Setting up test environment..."
	mkdir -p reports screenshots logs
	@echo "✅ Test environment setup complete!"

# Run all tests
test:
	@echo "Running all Selenium tests..."
	python run_tests.py --verbose

# Run smoke tests
test-smoke:
	@echo "Running smoke tests..."
	python run_tests.py --type smoke --verbose

# Run regression tests
test-regression:
	@echo "Running regression tests..."
	python run_tests.py --type regression --verbose

# Run login tests
test-login:
	@echo "Running login tests..."
	python run_tests.py --type login --verbose

# Run dashboard tests
test-dashboard:
	@echo "Running dashboard tests..."
	python run_tests.py --type dashboard --verbose

# Run account tests
test-account:
	@echo "Running account tests..."
	python run_tests.py --type account --verbose

# Run transfer tests
test-transfer:
	@echo "Running transfer tests..."
	python run_tests.py --type transfer --verbose

# Run transaction tests
test-transaction:
	@echo "Running transaction tests..."
	python run_tests.py --type transaction --verbose

# Run tests in parallel
test-parallel:
	@echo "Running tests in parallel..."
	python run_tests.py --parallel 4 --verbose

# Clean test artifacts
clean:
	@echo "Cleaning test artifacts..."
	rm -rf reports/ screenshots/ logs/ .pytest_cache/ __pycache__/
	rm -rf .coverage htmlcov/ allure-results/ allure-report/
	find . -name "*.pyc" -delete
	find . -name "*.pyo" -delete
	@echo "✅ Cleanup complete!"

# Generate test reports
reports:
	@echo "Generating test reports..."
	pytest --html=reports/report.html --self-contained-html
	@echo "✅ Reports generated in reports/ directory"

# Run specific test file
test-file:
	@echo "Running specific test file: $(FILE)"
	pytest tests/$(FILE) -v

# Run tests with coverage
test-coverage:
	@echo "Running tests with coverage..."
	pytest --cov=tests --cov-report=html --cov-report=term
	@echo "✅ Coverage report generated in htmlcov/ directory"

# Run tests with Allure reporting
test-allure:
	@echo "Running tests with Allure reporting..."
	pytest --alluredir=reports/allure-results
	@echo "✅ Allure results generated in reports/allure-results/ directory"
	@echo "Run 'allure serve reports/allure-results' to view report"

# Run tests in headless mode
test-headless:
	@echo "Running tests in headless mode..."
	HEADLESS=true python run_tests.py --verbose

# Run tests with specific browser
test-browser:
	@echo "Running tests with browser: $(BROWSER)"
	python run_tests.py --browser $(BROWSER) --verbose

# Debug mode
debug:
	@echo "Running tests in debug mode..."
	pytest -v -s --tb=long

# Quick test (smoke tests only)
quick:
	@echo "Running quick smoke tests..."
	python run_tests.py --type smoke

# Full test suite
full:
	@echo "Running full test suite..."
	python run_tests.py --type regression --parallel 4

# CI/CD pipeline
ci:
	@echo "Running CI/CD pipeline tests..."
	python run_tests.py --type smoke --parallel 2
	@echo "✅ CI/CD pipeline tests completed!"

# Development setup
dev-setup: setup
	@echo "Setting up development environment..."
	pip install -r requirements.txt
	pip install pytest-cov black flake8 mypy
	@echo "✅ Development environment setup complete!"

# Lint code
lint:
	@echo "Running code linting..."
	flake8 tests/ --max-line-length=100
	black tests/ --check
	@echo "✅ Code linting complete!"

# Format code
format:
	@echo "Formatting code..."
	black tests/
	@echo "✅ Code formatting complete!"

# Type checking
type-check:
	@echo "Running type checking..."
	mypy tests/ --ignore-missing-imports
	@echo "✅ Type checking complete!"

# Security check
security:
	@echo "Running security checks..."
	pip install safety
	safety check
	@echo "✅ Security checks complete!"

# Update dependencies
update-deps:
	@echo "Updating dependencies..."
	pip install --upgrade -r requirements.txt
	@echo "✅ Dependencies updated!"

# Show test status
status:
	@echo "Test Status Report"
	@echo "=================="
	@echo "Reports directory:"
	@ls -la reports/ 2>/dev/null || echo "No reports directory"
	@echo ""
	@echo "Screenshots directory:"
	@ls -la screenshots/ 2>/dev/null || echo "No screenshots directory"
	@echo ""
	@echo "Logs directory:"
	@ls -la logs/ 2>/dev/null || echo "No logs directory"
