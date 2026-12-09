# Lab 4 – Fixtures and Test Data Management

## Student Information

- **Name:** Kaung Khant Htoo
- **Student ID:** 6705140027
- **Course:** 192-211 Automated Software Testing
- **Assignment:** Lab 4 – Fixtures and Test Data Management

---

## Introduction

This repository contains the laboratory work for **Lab 4 – Fixtures and Test Data Management**.

The purpose of this lab is to learn how to use pytest fixtures to prepare test data, manage setup and cleanup operations, and share reusable test resources.

Through practical exercises, the lab demonstrates how fixtures make automated tests easier to organize, reuse, and maintain.

---

## Learning Objectives

The main objectives of this lab are to learn how to:

- Create and use pytest fixtures.
- Reuse test objects across different test functions.
- Perform setup and teardown operations using `yield`.
- Understand different fixture scopes.
- Share fixtures between test files using `conftest.py`.
- Create factory fixtures that generate multiple objects with different values.

---

## Project Structure

```text
lab4/
├── bank.py
├── test_before.py
├── test_after.py
├── test_teardown.py
├── test_scope.py
├── test_session.py
├── conftest.py
├── test_shared_a.py
├── test_shared_b.py
├── test_factory.py
└── test_factory_advanced.py
```

### File Descriptions

- `bank.py`: Contains the `BankAccount` class with deposit and withdrawal operations.
- `test_before.py`: Demonstrates tests without using fixtures.
- `test_after.py`: Demonstrates how fixtures can provide reusable test objects.
- `test_teardown.py`: Demonstrates setup and cleanup using `yield`.
- `test_scope.py`: Demonstrates function and module fixture scopes.
- `test_session.py`: Demonstrates session-scoped fixtures.
- `conftest.py`: Stores shared fixtures that can be used by multiple test files.
- `test_shared_a.py`: Tests shared account fixtures.
- `test_shared_b.py`: Tests shared user and account fixtures.
- `test_factory.py`: Demonstrates factory fixtures for creating bank accounts.
- `test_factory_advanced.py`: Demonstrates an advanced factory fixture for creating users.

---

## Testing Sections

### Section 1: Your First Fixture

Introduces pytest fixtures and demonstrates how they provide reusable test data to test functions.

### Section 2: Setup and Teardown

Uses `yield` to separate setup and cleanup operations. A temporary file is created before testing and removed after the test finishes.

### Section 3: Fixture Scope

Explores different fixture scopes:

- `function`: Runs once for each test function.
- `class`: Runs once for each test class.
- `module`: Runs once for each test file.
- `session`: Runs once during the entire pytest test session.

### Section 4: Sharing Fixtures with `conftest.py`

Demonstrates how fixtures can be shared between multiple test files without importing them directly.

### Section 5: Factory Fixtures

Uses factory fixtures to create multiple objects with different values. The advanced example also uses teardown to report how many users were created during a test.

---

## How to Run

### 1. Activate the Virtual Environment

From the repository root:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 2. Move into the Lab 4 Folder

```powershell
cd lab4
```

### 3. Run All Tests

```powershell
pytest -v
```

### 4. Run Individual Test Files

```powershell
pytest test_before.py -v
pytest test_after.py -v
pytest test_teardown.py -v -s
pytest test_scope.py -v -s
pytest test_session.py -v -s
pytest test_shared_a.py test_shared_b.py -v
pytest test_factory.py -v
pytest test_factory_advanced.py -v -s
```

---

## Technologies Used

- **Python** – Programming language
- **pytest** – Automated testing framework
- **Git / GitHub** – Version control
- **Visual Studio Code** – Code editor
- **Windows PowerShell** – Command-line environment
