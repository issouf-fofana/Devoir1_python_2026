import re


def validate_email(email):
    """Validate email format"""
    if not email:
        return True  # Optional field
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_phone(phone):
    """Validate phone number (basic validation)"""
    if not phone:
        return True  # Optional field
    # Remove spaces, dashes, etc.
    cleaned = re.sub(r'[^\d+]', '', phone)
    # Should start with + or digit, at least 7 digits
    return len(cleaned) >= 7 and (cleaned.startswith('+') or cleaned[0].isdigit())


def validate_positive_number(value):
    """Validate positive number"""
    try:
        return float(value) >= 0
    except (ValueError, TypeError):
        return False


def validate_integer(value):
    """Validate integer"""
    try:
        int(value)
        return True
    except (ValueError, TypeError):
        return False