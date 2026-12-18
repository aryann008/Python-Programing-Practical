# Name: Your Name | Roll No: Your RollNo | Unit: 2 | Question: 2.1 (helper module)
"""Helper functions for the Retail Billing System."""

GST_RATE = 0.18


def tiered_discount(subtotal):
    """Return discount rate based on subtotal."""
    if subtotal >= 5000: return 0.15
    if subtotal >= 2000: return 0.10
    if subtotal >= 1000: return 0.05
    return 0.0


def add_gst(amount):
    return round(amount * GST_RATE, 2)


def line_total(price, qty):
    return round(price * qty, 2)


def format_line(name, qty, price):
    return f"{name:<20}{qty:>5}{price:>10.2f}{line_total(price, qty):>12.2f}"
