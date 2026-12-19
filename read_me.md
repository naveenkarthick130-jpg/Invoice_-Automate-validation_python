
# Invoice Processing - Automated Validation

## Project Overview
This project automates invoice validation using Python.

## Objective
- Validate positive invoice quantities.
- Validate unit prices.
- Calculate invoice totals using Decimal.
- Separate valid and invalid invoice records.

## Technologies
- Python 3
- CSV
- Decimal
- Unittest

## Project Structure

Invoice_Validation/
- practice-data.csv
- validate_invoice.py
- test_validation.py
- valid-invoices.csv
- invalid-invoices.csv
- validation-report.txt
- README.md
- screenshots/

## How to Run

Step 1: Open the project folder.

Step 2: Run the invoice validation program.

```bash
python validate_invoice.py
```

Step 3: Run automated tests.

```bash
python -m unittest test_validation -v
```

## Validation Rules
1. Quantity must be greater than zero.
2. Quantity must be an integer.
3. Unit price must be a valid finite decimal.
4. Invalid records are rejected with error messages.
5. Valid invoice totals are calculated using Decimal.

## Assumptions
- Practice data is synthetic.
- No real customer information is used.
- Tax and discounts are not included.

## Limitations
- No database integration.
- No PDF invoice extraction.
- No tax or discount calculations.

## Output Files
- valid-invoices.csv
- invalid-invoices.csv
- validation-report.txt

## Conclusion
The application demonstrates automated invoice
validation and accurate decimal-based calculations.
