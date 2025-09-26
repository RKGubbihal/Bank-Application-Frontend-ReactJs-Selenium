#!/usr/bin/env python3
"""
Test Runner for Bank Management System Selenium Tests
"""

import subprocess
import sys
import os
import argparse
from datetime import datetime

def create_directories():
    """Create necessary directories for test execution"""
    directories = ['reports', 'screenshots', 'logs']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

def run_tests(test_type=None, browser=None, parallel=None, verbose=False):
    """Run Selenium tests with specified parameters"""
    
    # Create necessary directories
    create_directories()
    
    # Base pytest command
    cmd = ['python', '-m', 'pytest']
    
    # Add test path
    cmd.append('tests/')
    
    # Add markers based on test type
    if test_type:
        if test_type == 'smoke':
            cmd.extend(['-m', 'smoke'])
        elif test_type == 'regression':
            cmd.extend(['-m', 'regression'])
        elif test_type == 'login':
            cmd.extend(['-m', 'login'])
        elif test_type == 'dashboard':
            cmd.extend(['-m', 'dashboard'])
        elif test_type == 'account':
            cmd.extend(['-m', 'account'])
        elif test_type == 'transfer':
            cmd.extend(['-m', 'transfer'])
        elif test_type == 'transaction':
            cmd.extend(['-m', 'transaction'])
    
    # Add parallel execution
    if parallel:
        cmd.extend(['-n', str(parallel)])
    
    # Add verbosity
    if verbose:
        cmd.append('-v')
    else:
        cmd.append('-q')
    
    # Add HTML report
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    cmd.extend(['--html', f'reports/report_{timestamp}.html'])
    cmd.append('--self-contained-html')
    
    # Add allure report
    cmd.extend(['--alluredir', 'reports/allure-results'])
    
    # Add test timeout
    cmd.extend(['--timeout', '300'])
    
    # Add max failures
    cmd.extend(['--maxfail', '5'])
    
    print(f"Running command: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(cmd, check=True)
        print("✅ All tests passed successfully!")
        return result.returncode
    except subprocess.CalledProcessError as e:
        print(f"❌ Tests failed with exit code: {e.returncode}")
        return e.returncode

def main():
    parser = argparse.ArgumentParser(description='Run Selenium tests for Bank Management System')
    parser.add_argument('--type', choices=['smoke', 'regression', 'login', 'dashboard', 'account', 'transfer', 'transaction'],
                       help='Type of tests to run')
    parser.add_argument('--browser', choices=['chrome', 'firefox', 'edge'], default='chrome',
                       help='Browser to use for testing')
    parser.add_argument('--parallel', type=int, help='Number of parallel test executions')
    parser.add_argument('--verbose', '-v', action='store_true', help='Verbose output')
    parser.add_argument('--install-deps', action='store_true', help='Install dependencies before running tests')
    
    args = parser.parse_args()
    
    # Install dependencies if requested
    if args.install_deps:
        print("Installing dependencies...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], check=True)
        print("✅ Dependencies installed successfully!")
    
    # Run tests
    print(f"🚀 Starting Selenium tests...")
    print(f"Test type: {args.type or 'all'}")
    print(f"Browser: {args.browser}")
    print(f"Parallel: {args.parallel or 'sequential'}")
    print(f"Verbose: {args.verbose}")
    
    exit_code = run_tests(
        test_type=args.type,
        browser=args.browser,
        parallel=args.parallel,
        verbose=args.verbose
    )
    
    if exit_code == 0:
        print("🎉 Test execution completed successfully!")
    else:
        print("💥 Test execution failed!")
    
    sys.exit(exit_code)

if __name__ == '__main__':
    main()
