
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

INPUT_FILE = "practice-data.csv"
VALID_FILE = "valid-invoices.csv"
INVALID_FILE = "invalid-invoices.csv"
REPORT_FILE = "validation-report.txt"

CENT = Decimal("0.01")


def validate_invoice(row):

    errors = []

    required_fields = [
        "invoice_id",
        "date",
        "customer_code",
        "quantity",
        "unit_price",
        "tax_rate"
    ]

    # Check missing fields
    for field in required_fields:
        if not row.get(field) or not row[field].strip():
            errors.append(f"Missing {field}")

    if errors:
        return False, errors

    # Validate quantity
    try:
        quantity = int(row["quantity"])

        if quantity <= 0:
            errors.append("Quantity must be positive")

    except ValueError:
        errors.append("Quantity must be an integer")

    # Validate unit price
    try:
        price = Decimal(row["unit_price"])

        if not price.is_finite():
            errors.append("Unit price must be finite")
        elif price < 0:
            errors.append("Unit price cannot be negative")

    except InvalidOperation:
        errors.append("Invalid unit price")

    # Validate tax rate
    try:
        tax_rate = Decimal(row["tax_rate"])

        if not tax_rate.is_finite():
            errors.append("Tax rate must be finite")
        elif tax_rate < 0 or tax_rate > 100:
            errors.append("Tax rate must be between 0 and 100")

    except InvalidOperation:
        errors.append("Invalid tax rate")

    return len(errors) == 0, errors


def calculate_total(quantity, price, tax_rate):

    subtotal = Decimal(quantity) * price

    tax_amount = (
        subtotal * tax_rate / Decimal("100")
    ).quantize(CENT, rounding=ROUND_HALF_UP)

    invoice_total = subtotal + tax_amount

    return subtotal, tax_amount, invoice_total


def process_invoices():

    valid_records = []
    invalid_records = []

    try:
        with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            required_headers = [
                "invoice_id",
                "date",
                "customer_code",
                "quantity",
                "unit_price",
                "tax_rate"
            ]

            if reader.fieldnames != required_headers:
                raise ValueError(
                    "CSV headers do not match the expected format"
                )

            for line_number, row in enumerate(reader, start=2):

                is_valid, errors = validate_invoice(row)

                if is_valid:

                    quantity = int(row["quantity"])
                    price = Decimal(row["unit_price"])
                    tax_rate = Decimal(row["tax_rate"])

                    subtotal, tax_amount, invoice_total = calculate_total(
                        quantity, price, tax_rate
                    )

                    valid_records.append({
                        "invoice_id": row["invoice_id"],
                        "date": row["date"],
                        "customer_code": row["customer_code"],
                        "quantity": quantity,
                        "unit_price": format(price, ".2f"),
                        "tax_rate": format(tax_rate, "f"),
                        "subtotal": format(subtotal, ".2f"),
                        "tax_amount": format(tax_amount, ".2f"),
                        "invoice_total": format(invoice_total, ".2f")
                    })

                else:

                    invalid_records.append({
                        "row_number": line_number,
                        "invoice_id": row.get("invoice_id", ""),
                        "errors": "; ".join(errors)
                    })

        # Write valid records
        valid_headers = [
            "invoice_id",
            "date",
            "customer_code",
            "quantity",
            "unit_price",
            "tax_rate",
            "subtotal",
            "tax_amount",
            "invoice_total"
        ]

        with open(VALID_FILE, "w", newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(file, fieldnames=valid_headers)
            writer.writeheader()
            writer.writerows(valid_records)

        # Write invalid records
        invalid_headers = [
            "row_number",
            "invoice_id",
            "errors"
        ]

        with open(INVALID_FILE, "w", newline="", encoding="utf-8") as file:

            writer = csv.DictWriter(file, fieldnames=invalid_headers)
            writer.writeheader()
            writer.writerows(invalid_records)

        # Generate report
        with open(REPORT_FILE, "w", encoding="utf-8") as file:

            file.write("INVOICE VALIDATION REPORT\n")
            file.write("=========================\n\n")

            file.write(
                f"Total records: {len(valid_records) + len(invalid_records)}\n"
            )
            file.write(f"Valid records: {len(valid_records)}\n")
            file.write(f"Invalid records: {len(invalid_records)}\n")

        print("Invoice validation completed!")
        print("--------------------------------")
        print("Total records:", len(valid_records) + len(invalid_records))
        print("Valid records:", len(valid_records))
        print("Invalid records:", len(invalid_records))
        print("Valid output:", VALID_FILE)
        print("Invalid output:", INVALID_FILE)
        print("Report:", REPORT_FILE)

    except (FileNotFoundError, ValueError) as error:
        print("Error:", error)


if __name__ == "__main__":
    process_invoices()
