from pathlib import Path
from datetime import datetime
from typing import List, Dict
from .cart import CartItem

def save_text_receipt(shop: Dict, items: List[CartItem], totals: Dict, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime('%Y%m%d_%H%M%S')
    path = output_dir / f'receipt_{ts}.txt'

    lines = []
    lines.append(shop.get('name', 'Pastry Shop'))
    if shop.get('address'):
        lines.append(shop['address'])
    if shop.get('phone'):
        lines.append(shop['phone'])

    lines.append('-' * 64)
    lines.append('{:<24} {:>3} {:>12} {:>12}'.format('Item', 'Qty', 'Price', 'Total'))
    lines.append('-' * 64)

    for it in items:
        lines.append('{:<24} {:>3} {:>12.2f} {:>12.2f}'.format(it.name, it.qty, it.unit_price, it.total))

    lines.append('-' * 64)
    lines.append('Subtotal:{:>49.2f}'.format(totals['subtotal']))
    if totals['discount'] > 0:
        lines.append('Discount ({:.0f}%):{:>40.2f}'.format(totals['discount_pct'], totals['discount']))
    if totals['tax'] > 0:
        lines.append('Tax ({:.0f}%):{:>47.2f}'.format(totals['tax_pct'], totals['tax']))
    lines.append('Grand Total:{:>42.2f}'.format(totals['grand_total']))
    lines.append('-' * 64)
    lines.append('Thank you! Come again.')

    # IMPORTANT: keep this as ONE physical line (no auto-wrap)
    path.write_text('\n'.join(lines), encoding='utf-8')
    return path