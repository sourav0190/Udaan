# Name: Prachi | Question 6 - The pricing rules, written once


def apply_discount(amount, percent=10, max_discount=150):
    """Give `percent` off `amount`, but never more than `max_discount` rupees."""
    discount = min(amount * percent / 100, max_discount)
    return discount, amount - discount


def final_bill(subtotal, gst_percent=5, delivery_fee=30, free_delivery_above=500):
    """Return subtotal, GST, delivery charge, and total bill as a dictionary."""
    gst = round(subtotal * gst_percent / 100, 2)
    delivery = 0 if subtotal >= free_delivery_above else delivery_fee
    total = round(subtotal + gst + delivery, 2)
    return {"subtotal": subtotal, "gst": gst, "delivery": delivery, "total": total}


# Run the normal rules on these two orders:
for subtotal in (308, 1600):
    discount, taxable = apply_discount(subtotal)
    bill = final_bill(taxable)
    print(f"Order of {subtotal}")
    print(f"  discount : -{discount}")
    print(f"  taxable  :  {taxable}")
    print(f"  GST 5%   : +{bill['gst']}")
    print(f"  delivery : +{bill['delivery']}")
    print(f"  TOTAL    :  {bill['total']}\n")

# Then, without editing either function, produce the Diwali bill:
discount, after = apply_discount(1600, percent=25, max_discount=500)
print(f"Diwali offer on 1600 -> {discount} {after}")
print("Bill with 18% GST    ->", final_bill(after, gst_percent=18, delivery_fee=0))
print(apply_discount.__doc__.splitlines()[0])
