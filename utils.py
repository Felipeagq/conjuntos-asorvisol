"""
Utility functions for the Residential Recycling System.

Includes:
- Password hashing and verification (plain or sha256)
- Date helpers for weekly logic
"""

import hashlib
from datetime import date, timedelta

def hash_password(password: str, method: str = "plain") -> str:
    """
    Hash a password using the specified method.
    - "plain": returns the password as-is (not secure, demo only)
    - "sha256": returns a SHA-256 hash
    """
    if method == "sha256":
        return hashlib.sha256(password.encode()).hexdigest()
    return password  # Plain text (not secure, for demo only)

def verify_password(password: str, hashed: str, method: str = "plain") -> bool:
    """
    Verify a password against its hash.
    - "plain": compares directly
    - "sha256": hashes and compares
    """
    if method == "sha256":
        return hash_password(password, method) == hashed
    return password == hashed

def same_week(date1: date, date2: date) -> bool:
    """
    Check if two dates are in the same ISO week (year, week number).
    Used to prevent duplicate recycling entries within the same week.
    """
    return date1.isocalendar()[:2] == date2.isocalendar()[:2]

def get_current_week_range(today: date = None):
    """
    Return the start and end dates of the current ISO week.
    Useful for reporting and validation.
    """
    if today is None:
        today = date.today()
    start = today - timedelta(days=today.weekday())
    end = start + timedelta(days=6)
    return start, end