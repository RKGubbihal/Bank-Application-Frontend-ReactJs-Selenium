#!/usr/bin/env python3
"""
Setup script for Bank Management System Selenium Tests
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="bank-management-selenium-tests",
    version="1.0.0",
    author="Bank Management System Team",
    author_email="team@bankmanagement.com",
    description="Comprehensive Selenium test suite for Bank Management System",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/bankmanagement/selenium-tests",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Software Development :: Testing",
        "Topic :: Software Development :: Quality Assurance",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest-cov",
            "black",
            "flake8",
            "mypy",
        ],
    },
    entry_points={
        "console_scripts": [
            "run-bank-tests=run_tests:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
