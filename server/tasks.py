import pandas as pd
import io
from typing import Tuple

# ─────────────────────────────────────────────
# TASK 1: EASY — Fix missing values + basic formatting
# ─────────────────────────────────────────────
EASY_DIRTY_CSV = """name,age,salary,department
Alice,30,50000,Engineering
Bob,,45000,Marketing
Charlie,25,,Engineering
,28,60000,HR
Eve,35,70000,
Frank,40,55000,Engineering
"""

EASY_DESCRIPTION = """Fix the following issues in this employee CSV:
1. Fill missing 'age' values with the column median
2. Fill missing 'salary' values with the column median  
3. Fill missing 'name' with 'Unknown'
4. Fill missing 'department' with 'General'
Return a clean, complete CSV with all rows filled."""

EASY_EXPECTED = {
    "name": ["Alice", "Bob", "Charlie", "Unknown", "Eve", "Frank"],
    "age": [30, 30, 25, 28, 35, 40],         # median of [30,25,28,35,40] = 30
    "salary": [50000, 45000, 52500, 60000, 70000, 55000],  # median of [50000,45000,60000,70000,55000]=55000 → 52500
    "department": ["Engineering", "Marketing", "Engineering", "HR", "General", "Engineering"]
}


def grade_easy(submitted_csv: str) -> Tuple[float, str]:
    """Returns (score 0.0-1.0, feedback string)"""
    try:
        df = pd.read_csv(io.StringIO(submitted_csv.strip()))
    except Exception as e:
        return 0.0, f"Could not parse CSV: {e}"

    required_cols = {"name", "age", "salary", "department"}
    if not required_cols.issubset(set(df.columns)):
        return 0.1, f"Missing columns. Expected: {required_cols}, got: {set(df.columns)}"

    score = 0.0
    feedback_parts = []

    # Check no nulls (worth 0.4)
    null_count = df.isnull().sum().sum()
    if null_count == 0:
        score += 0.4
        feedback_parts.append("✓ No missing values")
    else:
        score += max(0, 0.4 - (null_count * 0.1))
        feedback_parts.append(f"✗ Still {null_count} missing values")

    # Check row count (worth 0.2)
    if len(df) == 6:
        score += 0.2
        feedback_parts.append("✓ Correct number of rows")
    else:
        feedback_parts.append(f"✗ Expected 6 rows, got {len(df)}")

    # Check values are reasonable (worth 0.4)
    try:
        if df["age"].between(18, 100).all():
            score += 0.2
            feedback_parts.append("✓ Age values look valid")
        if df["salary"].between(10000, 200000).all():
            score += 0.2
            feedback_parts.append("✓ Salary values look valid")
    except Exception:
        feedback_parts.append("✗ Could not validate numeric columns")

    return round(min(score, 1.0), 2), " | ".join(feedback_parts)


# ─────────────────────────────────────────────
# TASK 2: MEDIUM — Fix types, duplicates, inconsistent formatting
# ─────────────────────────────────────────────
MEDIUM_DIRTY_CSV = """product_id,product_name,price,category,in_stock
P001,Laptop,999.99,electronics,True
P002,Mouse,  25.50 ,Electronics,true
P001,Laptop,999.99,electronics,True
P003,Keyboard,UNKNOWN,Electronics,False
P004,Monitor,349.99,ELECTRONICS,1
P005,Webcam,-15.00,Electronics,False
P006,Headphones,79.99,electronics,0
P002,mouse,25.50,Electronics,TRUE
"""

MEDIUM_DESCRIPTION = """Fix these issues in the product CSV:
1. Remove duplicate rows (same product_id)
2. Standardize 'category' to Title Case (e.g., 'Electronics')
3. Fix 'price': replace 'UNKNOWN' with 0.0, fix negative prices to 0.0, strip whitespace
4. Standardize 'in_stock' to boolean True/False (handle 1/0/true/false/TRUE/FALSE)
5. Standardize 'product_name' to Title Case
Return 6 unique products, clean and consistent."""


def grade_medium(submitted_csv: str) -> Tuple[float, str]:
    try:
        df = pd.read_csv(io.StringIO(submitted_csv.strip()))
    except Exception as e:
        return 0.0, f"Could not parse CSV: {e}"

    score = 0.0
    feedback_parts = []

    # Deduplication (0.25)
    if df["product_id"].nunique() == len(df) and len(df) == 6:
        score += 0.25
        feedback_parts.append("✓ Duplicates removed correctly")
    else:
        feedback_parts.append(f"✗ Expected 6 unique rows, got {len(df)} rows, {df['product_id'].nunique()} unique IDs")

    # Category formatting (0.25)
    if "category" in df.columns:
        categories = df["category"].dropna().tolist()
        correctly_cased = all(c == c.title() for c in categories)
        if correctly_cased:
            score += 0.25
            feedback_parts.append("✓ Category formatting correct")
        else:
            feedback_parts.append(f"✗ Category not title-cased: {categories}")

    # Price validity (0.25)
    if "price" in df.columns:
        try:
            prices = pd.to_numeric(df["price"], errors="coerce")
            if prices.isna().sum() == 0 and (prices >= 0).all():
                score += 0.25
                feedback_parts.append("✓ All prices valid and non-negative")
            else:
                feedback_parts.append(f"✗ Price issues: nulls={prices.isna().sum()}, negatives={(prices<0).sum()}")
        except Exception:
            feedback_parts.append("✗ Could not parse price column")

    # Boolean standardization (0.25)
    if "in_stock" in df.columns:
        valid_bools = df["in_stock"].apply(
            lambda x: str(x).strip() in {"True", "False"}
        ).all()
        if valid_bools:
            score += 0.25
            feedback_parts.append("✓ in_stock is properly boolean")
        else:
            feedback_parts.append(f"✗ in_stock has non-boolean values: {df['in_stock'].unique()}")

    return round(min(score, 1.0), 2), " | ".join(feedback_parts)


# ─────────────────────────────────────────────
# TASK 3: HARD — Multi-issue messy dataset
# ─────────────────────────────────────────────
HARD_DIRTY_CSV = """transaction_id,customer_email,amount,date,status,country
T001,alice@example.com,150.00,2024-01-15,completed,US
T002,BOB@EXAMPLE.COM,  -50.00 ,15/01/2024,COMPLETED,United States
T003,charlie@example,200.00,2024-01-16,pending,USA
T004,alice@example.com,150.00,2024-01-15,completed,US
T005,,75.50,2024-01-17,failed,UK
T006,eve@example.com,INVALID,2024-01-18,completed,GB
T007,frank@example.com,300.00,01-19-2024,refunded,Canada
T008,grace@example.com,125.00,2024-01-20,Completed,CA
T009,henry@@example.com,90.00,2024-01-21,completed,US
T010,iris@example.com,450.00,2024/01/22,completed,United Kingdom
"""

HARD_DESCRIPTION = """Fix ALL issues in this transactions CSV:
1. Normalize all emails to lowercase; remove rows with invalid emails (missing @, double @@, missing domain)
2. Remove duplicate transactions (same transaction_id)
3. Standardize all dates to YYYY-MM-DD format (handle MM/DD/YYYY, DD/MM/YYYY, YYYY/MM/DD, MM-DD-YYYY)
4. Fix 'amount': replace INVALID with 0.0, fix negative values to their absolute value
5. Normalize 'status' to lowercase (completed, pending, failed, refunded)
6. Normalize 'country' to 2-letter ISO codes: US, GB, CA (United States→US, USA→US, UK→GB, United Kingdom→GB, Canada→CA)
7. Fill missing customer_email with 'unknown@unknown.com'
Return only valid, clean rows."""


def grade_hard(submitted_csv: str) -> Tuple[float, str]:
    try:
        df = pd.read_csv(io.StringIO(submitted_csv.strip()))
    except Exception as e:
        return 0.0, f"Could not parse CSV: {e}"

    score = 0.0
    feedback_parts = []

    # Email normalization (0.2)
    if "customer_email" in df.columns:
        emails = df["customer_email"].dropna()
        all_lower = all(e == e.lower() for e in emails)
        # Invalid emails: charlie@example (no TLD), henry@@example.com (double @) should be removed or fixed
        has_double_at = any("@@" in str(e) for e in emails)
        if all_lower and not has_double_at:
            score += 0.2
            feedback_parts.append("✓ Emails normalized")
        else:
            feedback_parts.append("✗ Email issues remain")

    # Date format (0.2)
    if "date" in df.columns:
        try:
            parsed = pd.to_datetime(df["date"], format="%Y-%m-%d", errors="coerce")
            if parsed.isna().sum() == 0:
                score += 0.2
                feedback_parts.append("✓ All dates in YYYY-MM-DD format")
            else:
                feedback_parts.append(f"✗ {parsed.isna().sum()} dates not in YYYY-MM-DD format")
        except Exception:
            feedback_parts.append("✗ Date parsing failed")

    # Amount validity (0.2)
    if "amount" in df.columns:
        try:
            amounts = pd.to_numeric(df["amount"], errors="coerce")
            if amounts.isna().sum() == 0 and (amounts >= 0).all():
                score += 0.2
                feedback_parts.append("✓ All amounts valid and non-negative")
            else:
                feedback_parts.append(f"✗ Amount issues: {amounts.isna().sum()} nulls, {(amounts<0).sum()} negatives")
        except Exception:
            feedback_parts.append("✗ Amount column broken")

    # Status normalization (0.2)
    if "status" in df.columns:
        valid_statuses = {"completed", "pending", "failed", "refunded"}
        statuses = set(df["status"].str.lower().unique())
        if statuses.issubset(valid_statuses):
            score += 0.2
            feedback_parts.append("✓ Status values normalized")
        else:
            feedback_parts.append(f"✗ Unexpected statuses: {statuses - valid_statuses}")

    # Country ISO codes (0.2)
    if "country" in df.columns:
        valid_countries = {"US", "GB", "CA", "unknown"}
        countries = set(df["country"].dropna().unique())
        if countries.issubset(valid_countries):
            score += 0.2
            feedback_parts.append("✓ Country codes standardized")
        else:
            feedback_parts.append(f"✗ Non-ISO country values: {countries - valid_countries}")

    return round(min(score, 1.0), 2), " | ".join(feedback_parts)


# Registry — used by environment.py
TASKS = {
    "easy": {
        "dirty_csv": EASY_DIRTY_CSV,
        "description": EASY_DESCRIPTION,
        "grader": grade_easy,
        "max_steps": 5,
    },
    "medium": {
        "dirty_csv": MEDIUM_DIRTY_CSV,
        "description": MEDIUM_DESCRIPTION,
        "grader": grade_medium,
        "max_steps": 7,
    },
    "hard": {
        "dirty_csv": HARD_DIRTY_CSV,
        "description": HARD_DESCRIPTION,
        "grader": grade_hard,
        "max_steps": 10,
    },
}
