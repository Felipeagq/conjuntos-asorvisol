"""
Configuration settings for the Residential Recycling System.
"""

# Default monthly administration fee (can be updated by admin)
DEFAULT_MONTHLY_FEE = 100000.0  # USD or local currency

# Password hashing (for demo, plain text; in production, use secure hash)
PASSWORD_HASH_METHOD = "plain"  # Options: "plain", "sha256", etc.

# Other global settings can be added here