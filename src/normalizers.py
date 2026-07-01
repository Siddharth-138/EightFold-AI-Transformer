import phonenumbers

def normalize_phone(phone_str: str) -> str:
    """Converts varying phone formats to E.164[cite: 22]."""
    try:
        parsed = phonenumbers.parse(phone_str, "US") # Default region fallback
        return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)
    except Exception:
        return phone_str # Return as-is if unparseable or return null based on policy

def canonicalize_skill(skill: str) -> str:
    """Lowercases and strips whitespace for canonical skills."""
    return skill.strip().lower()