#!/usr/bin/env python3
"""
Test script to check config values
"""

from config import POSTAL_CODES

print("=" * 50)
print("Config Test")
print("=" * 50)
print(f"POSTAL_CODES from config: {POSTAL_CODES}")
print(f"Type: {type(POSTAL_CODES)}")
print(f"Length: {len(POSTAL_CODES)}")
if POSTAL_CODES:
    print(f"First postal code: {POSTAL_CODES[0]}")
print("=" * 50) 