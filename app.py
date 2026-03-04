from pathlib import Path
from pastry.catalog import load_catalog
from pastry.cart import Cart
from pastry.billing import compute_totals
from pastry.receipt import save_text_receipt

SHOP = {
    'name': 'Sweet Bites Pastry Shop',
    'address': '123 Main Street, Gampaha',
    'phone': '+94 77 123 4567'
}

DEFAULT_TAX = 15.0


MENU = (
    "\nPastry Shop Catalog & Cart\n"
    "--------------------------\n"
    "1) View catalog\n"
    "2) Add item to cart (by code)\n"
    "3) View cart\n"
    "4) Remove item from cart\n"
    "5) Clear cart\n"
    "6) Checkout (create bill)\n"
    "0) Exit\n"
)


def print_catalog(catalog):
    print("\nCode  Item                     Price (LKR)")
    print("-" * 42)
    for i in catalog:
        # Using format() to avoid braces inside f-strings getting pasted wrong
        print("{:<4}  {:<22}  {:>10.2f}".format(i['code'], i['name'], i['price']))

def print_cart(cart: Cart):
    items = cart.list_items()
    if not items:
        print("\nCart is empty.")
        return
    print("\nItem                     Qty     Price       Total")
    print("-" * 52)
    for it in items:
        print("{:<22}  {:>3}  {:>10.2f}  {:>10.2f}".format(it.name, it.qty, it.unit_price, it.total))

def ask_float(prompt: str, default: float = 0.0) -> float:
    raw = input(prompt).strip()
    if raw == "":
        return default
    try:
        val = float(raw)
        if val < 0:
            print("Please enter a non-negative number.")
            return ask_float(prompt, default)
        return val
    except ValueError:
        print("Invalid number.")
        return ask_float(prompt, default)

def main():
    catalog = load_catalog()
    cart = Cart(catalog)

    while True:
        print(MENU)
        choice = input("Select option: ").strip()

        if choice == "1":
            print_catalog(catalog)

        elif choice == "2":
            code = input("Enter item code (e.g., P01): ").strip().upper()
            qty_raw = input("Quantity: ").strip()
            if not qty_raw.isdigit() or int(qty_raw) <= 0:
                print("Invalid quantity.")
                continue
            try:
                cart.add(code, int(qty_raw))
                print("Added to cart.")
            except ValueError as e:
                print("Error:", e)

        elif choice == "3":
            print_cart(cart)

        elif choice == "4":
            code = input("Enter code to remove: ").strip().upper()
            cart.remove(code)
            print("Removed (if present).")

        elif choice == "5":
            cart.clear()
            print("Cart cleared.")

        elif choice == "6":
            if cart.is_empty():
                print("Cart is empty.")
                continue

            discount = ask_float("Discount % (blank=0): ", default=0.0)
            tax = ask_float("Tax % (blank={}): ".format(DEFAULT_TAX), default=DEFAULT_TAX)

            items = cart.list_items()
            totals = compute_totals(items, discount, tax)

            print("\nBill Summary:")
            print("-" * 52)
            for it in items:
                # Example: Chicken Puff            x2  @   240.00 =>   480.00
                print("{:<22} x{:<3} @ {:>7.2f} => {:>8.2f}".format(it.name, it.qty, it.unit_price, it.total))
            print("-" * 52)
            print("Subtotal      : LKR {:,.2f}".format(totals['subtotal']))
            if totals['discount']:
                print("Discount {:g}% : LKR {:,.2f}".format(totals['discount_pct'], totals['discount']))
            if totals['tax']:
                print("Tax {:g}%      : LKR {:,.2f}".format(totals['tax_pct'], totals['tax']))
            print("Grand Total   : LKR {:,.2f}".format(totals['grand_total']))

            receipts_dir = Path(__file__).resolve().parents[1] / "receipts"
            path = save_text_receipt(SHOP, items, totals, receipts_dir)
            print("Receipt saved to:", path)
            cart.clear()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()