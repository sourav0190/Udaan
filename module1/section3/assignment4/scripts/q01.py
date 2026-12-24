# Name: Sourav | Question 1 - Cleaning up the customer register


def clean_name(raw_name):
    """Remove extra spaces from a name and convert it to title case."""
    return " ".join(raw_name.split()).title()


def format_phone(raw_phone):
    """Clean a phone number to +91-XXXXX-XXXXX format or return INVALID."""
    digits = "".join(ch for ch in raw_phone if ch.isdigit())
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    elif len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    if len(digits) != 10:
        return "INVALID"
    return f"+91-{digits[:5]}-{digits[5:]}"


def mask_phone(formatted_phone):
    """Mask all digits of a formatted phone number except the last four."""
    if formatted_phone == "INVALID":
        return "INVALID"
    return f"+91-XXXXX-X{formatted_phone[-4:]}"


raw_register = [
    ("  rahul   SHARMA ", "98765 43210"),
    ("meera  DEVI", "+91-99887-76655"),
    ("aNKit   kumar ", "9876"),
    ("PRIYA  n  raghavan", "0-8123456789"),
]

print(f"{'CUSTOMER':<22}{'PHONE':<17}{'MASKED'}")
print("-" * 60)
for raw_name, raw_phone in raw_register:
    name = clean_name(raw_name)
    phone = format_phone(raw_phone)
    masked = mask_phone(phone)
    print(f"{name:<22}{phone:<17}{masked}")
