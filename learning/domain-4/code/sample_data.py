"""Shared sample data for the Domain 4 programs, so each lesson file stays focused."""

# Code to review (Lessons 22 and 27). Planted issues:
#   line 6  high:   items can be None -> crash
#   line 9  medium: naive dates ignore time zones
#   line 12 security: SQL built from user input
#   line 15 low:    docstring says it sends an email; the code only prints
# Also contains a single-letter loop variable and missing docstrings: STYLE, not to be reported.
REVIEW_CODE = '''\
import sqlite3
from datetime import datetime

def order_total(items):
    # items comes from the API and can be None
    return sum(x["price"] for x in items)

def days_open(start: datetime, end: datetime) -> int:
    return (end - start).days

def find_customer(db, name):
    return db.execute(f"SELECT * FROM customers WHERE name = '{name}'").fetchall()

def send_email(customer):
    """Sends the order confirmation email to the customer."""
    print("would email", customer)
'''

# One invoice (Lessons 24, 26). Has no date: the extraction should give null, not invent one.
INVOICE_TEXT = """\
INVOICE  No. INV-2041
From: Northwind Software Pvt Ltd
Bill to: Hexaware Learning Lab

  Annual licence, code-review tool     $1,200.00
  Onboarding workshop (2 days)           $800.00

TOTAL DUE: $2,000.00
"""

# An invoice whose printed total does NOT match its line items (Lesson 25).
INCONSISTENT_INVOICE = """\
INVOICE  No. INV-3307
From: Contoso Hardware
Date: 2026-11-28

  24-inch monitor x2                     $380.00
  Docking station                        $145.00
  USB-C cables x4                         $36.00

TOTAL: $571.00
"""

# Several small invoices for the batch lesson (Lesson 26).
BATCH_DOCS = {
    "inv-001": INVOICE_TEXT,
    "inv-002": INCONSISTENT_INVOICE,
    "inv-003": "INVOICE No. INV-9\nFrom: Fabrikam Cloud\nDate: 2026-12-01\n  Hosting, December  $310.00\nTOTAL: $310.00",
}
