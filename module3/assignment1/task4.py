# Name: Prachi | Module 3 Assignment 1 - Task 4: Turn messy text into validated, typed data

from pydantic import BaseModel, Field, ValidationError


class ReceiptItem(BaseModel):
    """Schema for a single purchased line item on a receipt."""

    name: str = Field(..., description="Item description as shown on the receipt")
    price: float = Field(..., description="Item price as a numeric value")


class Receipt(BaseModel):
    """Schema for a validated kirana store receipt."""

    merchant_name: str | None = Field(None, description="Store or merchant name")
    date: str | None = Field(None, description="Receipt date, or null if missing")
    total: float | None = Field(None, description="Final receipt total, or null if missing")
    items: list[ReceiptItem] = Field(default_factory=list, description="List of line items")


RAW_RECEIPT = """SHARMA KIRANA STORE 11-Feb-2026
Rice 5kg ........... 250
Milk 1L ............ 60
Bread .............. 30
TOTAL .............. 340"""

EXTRACTION_PROMPT = """Extract receipt data from the text below and return ONLY valid JSON matching this exact schema:
{
  "merchant_name": string or null,
  "date": string or null,
  "total": number or null,
  "items": [
    {
      "name": string,
      "price": number
    }
  ]
}
Rules:
- Return raw JSON only. Do not include markdown fences, comments, or extra prose.
- Use numeric values for all prices and totals (never strings).
- Use null for any field that is not visible in the text. Do NOT guess or invent values.

Receipt text:
""" + RAW_RECEIPT

# Sample 1: Valid JSON response matching the schema
VALID_JSON = """{
  "merchant_name": "SHARMA KIRANA STORE",
  "date": "11-Feb-2026",
  "total": 340,
  "items": [
    {"name": "Rice 5kg", "price": 250},
    {"name": "Milk 1L", "price": 60},
    {"name": "Bread", "price": 30}
  ]
}"""

# Sample 2: Deliberately invalid JSON (missing "date", price written as text, missing "name")
INVALID_JSON = """{
  "merchant_name": "SHARMA KIRANA STORE",
  "total": "three forty",
  "items": [
    {"name": "Rice 5kg", "price": 250},
    {"name": "Milk 1L", "price": "sixty"},
    {"price": 30}
  ]
}"""


def validate_receipt(label, json_text):
    """Validate a JSON string against Receipt and print either the parsed object or clear errors."""
    print(f"=== {label} ===")
    try:
        parsed = Receipt.model_validate_json(json_text)
    except ValidationError as exc:
        print("Validation FAILED cleanly (program did not crash):")
        for err in exc.errors():
            location = " -> ".join(str(part) for part in err["loc"])
            print(f"  - Field '{location}': {err['msg']} (got {err['input']!r})")
    else:
        print("Validation PASSED!")
        print(f"  Merchant : {parsed.merchant_name}")
        print(f"  Date     : {parsed.date}")
        print(f"  Total    : {parsed.total:.2f}")
        print("  Items    :")
        for item in parsed.items:
            print(f"    * {item.name}: {item.price:.2f}")
        print(f"  Raw model: {parsed}")


print("--- EXTRACTION PROMPT SENT TO MODEL ---")
print(EXTRACTION_PROMPT)
print()
validate_receipt("CASE 1: VALID MODEL RESPONSE", VALID_JSON)
print()
validate_receipt("CASE 2: INVALID MODEL RESPONSE", INVALID_JSON)
