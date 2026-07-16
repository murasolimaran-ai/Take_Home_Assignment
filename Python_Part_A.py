import sqlite3

def get_invoices_for_client(client_name, db_path="invoices.db"):
    """Fetch all invoices for a given client."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()


# Security bug here 
    query = "SELECT * FROM invoices WHERE client_name = ?"
    cursor.execute(query, (client_name,))

    return cursor.fetchall()


def calculate_invoice_total(line_items, tax_rate=0.18):
    """
    line_items: list of dicts like {"description": "...", "amount": 1050.50}
    Returns the total including tax.
    """
    subtotal = 0

# Logic bug here
    for i in line_items:
        subtotal += i["amount"]
    tax = subtotal * tax_rate
    total = subtotal + tax

# Precision bug here
    return round(total, 2)
    # return round(total)


def apply_bulk_discount(invoices, discount_percent):
    """
    Applies a discount to a batch of invoices.
    Mutates and returns the list.
    """
    for invoice in invoices:
        invoice["total"] = invoice["total"] - ( invoice["total"] * discount_percent / 100 )

    return invoices