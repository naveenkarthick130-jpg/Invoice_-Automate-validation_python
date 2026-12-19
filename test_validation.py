
import unittest
from decimal import Decimal

from validation import validate_invoice, calculate_total


def sample_row(**updates):
    row = {
        "invoice_id": "INV-TEST",
        "date": "2026-12-01",
        "customer_code": "CUST-TEST",
        "quantity": "2",
        "unit_price": "100.00",
        "tax_rate": "18"
    }

    row.update(updates)
    return row


class TestInvoiceValidation(unittest.TestCase):

    def test_positive_quantity(self):
        result, errors = validate_invoice(sample_row())

        self.assertTrue(result, errors)
        self.assertEqual(errors, [])

    def test_zero_quantity(self):
        result, errors = validate_invoice(
            sample_row(quantity="0")
        )

        self.assertFalse(result)
        self.assertIn("Quantity must be positive", errors)

    def test_negative_quantity(self):
        result, errors = validate_invoice(
            sample_row(quantity="-2")
        )

        self.assertFalse(result)
        self.assertIn("Quantity must be positive", errors)

    def test_invalid_quantity(self):
        result, errors = validate_invoice(
            sample_row(quantity="abc")
        )

        self.assertFalse(result)
        self.assertIn("Quantity must be an integer", errors)

    def test_invalid_price(self):
        result, errors = validate_invoice(
            sample_row(unit_price="invalid")
        )

        self.assertFalse(result)
        self.assertIn("Invalid unit price", errors)

    def test_invalid_tax_rate(self):
        result, errors = validate_invoice(
            sample_row(tax_rate="150")
        )

        self.assertFalse(result)
        self.assertIn(
            "Tax rate must be between 0 and 100",
            errors
        )

    def test_decimal_calculation(self):
        subtotal, tax, total = calculate_total(
            2,
            Decimal("450.50"),
            Decimal("18")
        )

        self.assertEqual(subtotal, Decimal("901.00"))
        self.assertEqual(tax, Decimal("162.18"))
        self.assertEqual(total, Decimal("1063.18"))


if __name__ == "__main__":
    unittest.main()
