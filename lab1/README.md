# Lab 1 – Testing Fundamentals and Your First Automated Test

## Student Information

- **Name:** Kaung Khant Htoo
- **Student ID:** 6705140027
- **Course:** 192-211 Automated Software Testing
- **Assignment:** Lab 1 – Testing Fundamentals and Your First Automated Test

---

## Introduction

This repository contains the laboratory work for **Lab 1 – Testing Fundamentals and Your First Automated Test**.

The purpose of this lab is to understand the basics of software testing and learn how to write and run automated tests using Python and the pytest framework.

Through practical exercises, the lab introduces test functions, basic assertions, calculator testing, and exception handling.

---

## Learning Objectives

The main objectives of this lab are to learn how to:

- Understand the basic purpose of software testing.
- Write simple automated tests using pytest.
- Use `assert` statements to check expected results.
- Test calculator operations.
- Identify and understand failed tests.
- Test how programs handle exceptions.

---

## Project Structure

```text
lab1/
├── calculator.py
├── test_first.py
└── test_calculator.py
```

### File Descriptions

- `calculator.py`: Contains the calculator functions used in the exercises.
- `test_first.py`: Contains the first basic automated test.
- `test_calculator.py`: Contains tests for calculator operations.

---

## Testing Sections

### Section 1: Your First Automated Test

Introduces the basic structure of a pytest test function and uses assertions to check whether the expected result is correct.

### Section 2: Calculator Testing

Tests calculator operations using separate test functions and checks whether each operation returns the expected result.

### Section 3: Failed Tests

Introduces failed test results and explains how they help identify problems in a program.

### Section 4: Exception Testing

Uses pytest to check whether the program raises the expected exception when an invalid operation is performed.

---

## How to Run

### 1. Activate the Virtual Environment

If the repository already has a virtual environment, activate it from the repository root:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 2. Run All Tests

From the `lab1` folder:

```powershell
pytest -v
```

### 3. Run Individual Test Files

```powershell
pytest test_first.py -v
pytest test_calculator.py -v
```

---

## Technologies Used

- **Python** – Programming language
- **pytest** – Automated testing framework
- **Git / GitHub** – Version control
- **Visual Studio Code** – Code editor
- **Windows PowerShell** – Command-line environment
