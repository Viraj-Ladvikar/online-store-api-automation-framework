# 🚀 Online Store API Automation Framework

---

# 📌 Project Overview

The **Online Store API Automation Framework** is a scalable and maintainable API Test Automation Framework developed using  **Python, Pytest, Requests Library, Faker, Allure Reports, and CI/CD practices** .

The framework automates REST API testing for an Online Store application covering:

* Products Module
* Cart Module
* User Module
* Authentication Module

It follows industry-standard automation framework design principles such as:

* API Object Model Pattern
* Data-Driven Testing
* Configuration Management
* Reusable Utilities
* Test Fixtures
* Reporting & Logging
* CI/CD Ready Architecture

This project demonstrates real-world API automation skills expected from QA Automation Engineers and SDETs.

---

# ✨ Features

### API Automation

* REST API Testing using Requests Library
* CRUD Operation Validation
* Authentication Testing
* Response Validation
* Schema Validation
* Data Integrity Verification

### Framework Features

* Pytest Framework
* Reusable API Endpoints
* Data Models using Python Dataclasses
* Dynamic Payload Generation
* Faker-based Test Data Creation
* Data-Driven Testing using JSON
* Configurable Environment Support
* Logging Support
* Allure Reporting
* HTML Reporting
* Parallel Execution
* Retry Failed Tests

---

# 🛠 Tech Stack

| Category            | Technology               |
| ------------------- | ------------------------ |
| Language            | Python                   |
| Test Framework      | Pytest                   |
| API Library         | Requests                 |
| Reporting           | Allure Reports           |
| Reporting           | Pytest HTML              |
| Test Data           | Faker                    |
| Data Driven Testing | JSON                     |
| Schema Validation   | JsonSchema               |
| JSON Parsing        | JsonPath-NG              |
| Parallel Execution  | Pytest-XDist             |
| CI/CD               | Jenkins / GitHub Actions |
| Version Control     | Git & GitHub             |

---

# 🏗 Framework Architecture

```text
                     +------------------+
                     |    Test Cases    |
                     +--------+---------+
                              |
                              |
            +-----------------+------------------+
            |                                    |
            v                                    v

     +--------------+                    +--------------+
     |    Routes    |                    |   Payloads   |
     +------+-------+                    +------+-------+
            |                                   |
            |                                   |
            v                                   v

     +--------------+                    +--------------+
     | Data Models  |                    |   Test Data  |
     +------+-------+                    +------+-------+
            |                                   |
            +----------------+------------------+
                             |
                             v

                   +-------------------+
                   |    Utilities      |
                   +-------------------+

                             |
                             v

                   +-------------------+
                   | Configuration     |
                   +-------------------+

                             |
                             v

                   +-------------------+
                   | Reports & Logs    |
                   +-------------------+

                             |
                             v

                   +-------------------+
                   | CI/CD Pipeline    |
                   +-------------------+
```

---

# 📂 Project Structure

```text
OnlineStoreAPI
│
├── configurations
│   └── config.ini
│
├── datamodels
│   ├── Product.py
│   ├── User.py
│   ├── Cart.py
│   ├── Address.py
│   ├── Name.py
│   ├── Geolocation.py
│   └── CartProduct.py
│
├── payloads
│   └── Payload.py
│
├── routes
│   └── Routes.py
│
├── testCases
│   ├── conftest.py
│   ├── test_product_tests.py
│   ├── test_product_datadriven_tests.py
│   ├── test_user_tests.py
│   ├── test_cart_tests.py
│   └── pytest.ini
│
├── testData
│   └── product.json
│
├── utils
│   ├── ConfigReader.py
│   ├── DataProviders.py
│   └── date_utils.py
│
├── reports
│
├── logs
│
├── requirements.txt
│
└── run.bat
```

---

# ⚙️ Prerequisites

Before running the framework, ensure the following are installed:

* Python 3.10+
* Pip
* Git
* Allure Commandline

Verify installation:

```bash
python --version
pip --version
git --version
allure --version
```

---

# 📥 Installation

Clone Repository

```bash
git clone https://github.com/yourusername/online-store-api-automation-framework.git
```

Navigate to Project

```bash
cd online-store-api-automation-framework
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔧 Environment Configuration

Update configuration values inside:

```text
configurations/config.ini
```

Example:

```ini
[API]
base_url=https://fakestoreapi.com

[TESTDATA]
productId=1
userId=1
cartId=1
limit=5
```

---

# ▶️ Running Tests

Run Entire Test Suite

```bash
pytest
```

Run Specific Module

```bash
pytest testCases/test_product_tests.py
```

Run User Tests

```bash
pytest testCases/test_user_tests.py
```

Run Cart Tests

```bash
pytest testCases/test_cart_tests.py
```

Run Smoke Tests

```bash
pytest -m smoke
```

Run Regression Tests

```bash
pytest -m regression
```

Run Tests in Parallel

```bash
pytest -n auto
```

Re-run Failed Tests

```bash
pytest --reruns 2
```

---

# 📊 Allure Reporting

Generate Allure Results

```bash
pytest --alluredir=allure-results
```

Generate Report

```bash
allure generate allure-results -o allure-report --clean
```

Open Report

```bash
allure open allure-report
```

---

# 📝 HTML Report

Generate HTML Report

```bash
pytest --html=reports/report.html --self-contained-html
```

---

# 📦 Test Data Management

The framework supports:

### Static Test Data

Stored under:

```text
testData/product.json
```

### Dynamic Test Data

Generated using:

```python
Faker()
```

Benefits:

* Randomized data
* Repeatable execution
* Reduced dependency on hardcoded values

---

# 🔗 API Endpoints Covered

## Products Module

| Method | Endpoint                      |
| ------ | ----------------------------- |
| GET    | /products                     |
| GET    | /products/{id}                |
| GET    | /products/categories          |
| GET    | /products/category/{category} |
| POST   | /products                     |
| PUT    | /products/{id}                |
| PATCH  | /products/{id}                |
| DELETE | /products/{id}                |

---

## Users Module

| Method | Endpoint    |
| ------ | ----------- |
| GET    | /users      |
| GET    | /users/{id} |
| POST   | /users      |
| PUT    | /users/{id} |
| PATCH  | /users/{id} |
| DELETE | /users/{id} |

---

## Cart Module

| Method | Endpoint             |
| ------ | -------------------- |
| GET    | /carts               |
| GET    | /carts/{id}          |
| GET    | /carts/user/{userId} |
| GET    | /carts?limit=x       |
| GET    | /carts?sort=asc      |
| POST   | /carts               |
| PUT    | /carts/{id}          |
| PATCH  | /carts/{id}          |
| DELETE | /carts/{id}          |

---

## Authentication

| Method | Endpoint    |
| ------ | ----------- |
| POST   | /auth/login |

---

# 🎯 Design Patterns Used

### API Object Model

Encapsulates API endpoints in Routes classes.

### Data Model Pattern

Uses Python Dataclasses for request payload modeling.

### Factory Payload Pattern

Reusable payload generation methods.

### Fixture-Based Architecture

Shared setup and teardown using Pytest Fixtures.

### Utility Layer

Reusable helper methods and configuration readers.

---

# 📋 Logging & Reporting

### Logging

* Request Logging
* Response Logging
* Error Logging
* Debug Information

### Reporting

* Allure Reports
* HTML Reports
* Pytest Execution Reports

---

# 🔄 CI/CD Integration

Framework is CI/CD ready.

Supports:

### Jenkins

```text
GitHub → Jenkins → Test Execution → Reports
```

### GitHub Actions

```text
Code Push
      ↓
GitHub Actions
      ↓
Pytest Execution
      ↓
Allure Report Generation
      ↓
Publish Results
```

---

# 💡 Automation Best Practices Implemented

✅ Reusable Components

✅ Centralized API Endpoints

✅ Configuration Driven Framework

✅ Data Driven Testing

✅ Dynamic Test Data

✅ Modular Design

✅ Independent Test Execution

✅ Scalable Architecture

✅ Reporting Integration

✅ CI/CD Compatibility

---

# 🚀 Future Enhancements

* Docker Integration
* GitHub Actions Pipeline
* Azure DevOps Integration
* API Contract Testing
* Performance Testing Integration
* Database Validation Layer
* Environment Profiles
* Slack Notifications
* Email Reporting
* OAuth2 Authentication Support

---

# 👨‍💻 Author

### Viraj Ladvikar

QA Automation Engineer | AI Testing | RAG Testing | API Testing | Playwright | Python | Pytest | CI/CD

**Skills**

* API Automation Testing
* Playwright Automation
* Python Automation Framework Development
* SQL Testing
* ETL Testing
* CI/CD Pipelines
* Allure Reporting
* Test Framework Design

---

# ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

🛠 Contribute improvements

📢 Share feedback

---

**Built with Python, Pytest, Requests, Faker, and Allure Reporting**
