#!/usr/bin/env python3

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="cloud-cost-monitoring",
    version="0.1.0",
    author="Cloud Cost Monitoring Team",
    author_email="support@example.com",
    description="Monitor and optimize cloud costs across multiple providers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/cloud-cost-monitoring",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: System :: Monitoring",
        "Topic :: Office/Business :: Financial",
    ],
    python_requires=">=3.9",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-asyncio>=0.21.1",
            "pytest-cov>=4.1.0",
            "black>=23.11.0",
            "flake8>=6.1.0",
            "mypy>=1.7.1",
            "pre-commit>=3.5.0",
        ],
        "aws": [
            "boto3>=1.34.0",
        ],
        "azure": [
            "azure-identity>=1.15.0",
            "azure-mgmt-costmanagement>=1.0.0",
        ],
        "gcp": [
            "google-cloud-billing>=1.11.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "cloud-cost-collect=cloud_cost_monitoring.scripts.collect_costs:main",
            "cloud-cost-reports=cloud_cost_monitoring.scripts.generate_reports:main",
            "cloud-cost-alerts=cloud_cost_monitoring.scripts.check_alerts:main",
            "cloud-cost-api=cloud_cost_monitoring.api.main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "cloud_cost_monitoring": ["config/*.yaml", "templates/*.j2"],
    },
)