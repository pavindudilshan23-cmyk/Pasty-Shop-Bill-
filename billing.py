from typing import List, Dict
from .cart import CartItem


def compute_totals(items: List[CartItem], discount_pct: float = 0.0, tax_pct: float = 0.0) -> Dict[str, float]:
    subtotal = round(sum(i.total for i in items), 2)
    discount = round(subtotal * (discount_pct/100.0), 2)
    taxable = max(subtotal - discount, 0.0)
    tax = round(taxable * (tax_pct/100.0), 2)
    grand_total = round(taxable + tax, 2)
    return {
        'subtotal': subtotal,
        'discount_pct': discount_pct,
        'discount': discount,
        'tax_pct': tax_pct,
        'tax': tax,
        'grand_total': grand_total
    }
