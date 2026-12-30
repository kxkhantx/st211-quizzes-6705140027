# Lab 7 - Code Coverage and Quality Metrics

**Course:** 192-211 Automated Software Testing

**Student:** Kaung Khant Htoo

**Student ID:** 6705140027

**Institution:** Siam University

## Overview
This lab explores Python code coverage using pytest and pytest-cov.

## Case Studies
1. Shipping System: Tests standard shipping, express shipping, invalid weights, heavy parcel surcharges, and free shipping.
2. Access Control: Tests administrator permissions and different user condition combinations.

## Coverage Concepts
- Statement Coverage
- Branch Coverage
- Condition Coverage

## How to Run
    python -m pytest lab7 -v

## Coverage Report
    python -m pytest lab7 --cov=lab7 --cov-config=lab7/.coveragerc --cov-branch --cov-report=term-missing

## Test Results
- Total tests: 13
- Passed: 13
- Failed: 0
- Statement coverage: 100%
- Branch coverage: 100%

## Conclusion
Code coverage helps identify untested code. However, 100% coverage does not guarantee that software is free from defects.
