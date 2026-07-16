# Prime Partners LLC – Full Stack Developer Take-Home Assignment

## Overview

This repository contains my solution for the Prime Partners LLC Full Stack Developer take-home assignment.

The assignment consists of:

- Part A – Python bug fixes
- Part B – React bug fixes
- Part C – RAG system design
- Part D – README

---

# Part A – Python Bug Fixes

## Bug 1 – SQL Injection (Security)

### Problem

The original code directly inserted the client name into the SQL query using string interpolation.

This could allow SQL Injection attacks if a malicious user provided specially crafted input.

### Fix

Replaced the dynamic SQL string with a parameterized query.

```python
query = "SELECT * FROM invoices WHERE client_name = ?"
cursor.execute(query, (client_name,))
```

### Why this matters

Parameterized queries prevent SQL Injection by treating user input as data rather than executable SQL.

---

## Bug 2 – Off-by-One Logic Error

### Problem

The loop skipped the final invoice line item because it iterated using:

```python
range(len(line_items) - 1)
```

This caused the invoice subtotal to be calculated incorrectly.

### Fix

Iterated directly through the list instead.

```python
for item in line_items:
    subtotal += item["amount"]
```

### Why this matters

Every invoice line item is now included in the subtotal calculation.

---

## Bug 3 – Precision / Rounding

### Problem

The original implementation used:

```python
round(total)
```

This rounded the total to the nearest integer, removing the decimal (currency) values.

### Fix

Rounded the total to two decimal places.

```python
return round(total, 2)
```

### Why this matters

Financial values should preserve two decimal places for accurate currency calculations.

---

# Part B – React Bug Fixes

## Bug 1 – Search Lag (One Keystroke Behind)

### Problem

The component filtered invoices using the previous value of `searchTerm` because React state updates are asynchronous.

### Fix

Used the current input value directly during filtering.

```javascript
const value = e.target.value;

setSearchTerm(value);

const result = invoices.filter((inv) =>
    inv.clientName.toLowerCase().includes(value.toLowerCase())
);

setFiltered(result);
```

### Why this matters

The search results now update immediately as the user types.

---

## Bug 2 – Missing React Key

### Problem

The rendered invoice list did not include a unique `key` prop.

```jsx
<li>{inv.clientName} — ${inv.total}</li>
```

### Fix

Added a unique key.

```jsx
<li key={inv.id}>
    {inv.clientName} — ${inv.total}
</li>
```

### Why this matters

React can efficiently identify list items during rendering and avoid unnecessary re-renders.

---

# Assumptions

- The `invoices` table exists in the SQLite database.
- Each invoice object contains a unique `id`.
- Each invoice contains:
  - `clientName`
  - `total`
- Each invoice line item contains:
  - `description`
  - `amount`
- `amount` is a numeric value.

---

# What I Would Improve With More Time

- Use `Decimal` instead of `float` for financial calculations.
- Close database connections using a context manager (`with sqlite3.connect(...)`).
- Add input validation.
- Add unit tests for Python functions.
- Add React component tests.
- Improve error handling.
- Optimize React by deriving the filtered list instead of storing it as state.

---

# Thank You

Thank you for reviewing my submission.

I look forward to discussing my solution during the walkthrough interview.