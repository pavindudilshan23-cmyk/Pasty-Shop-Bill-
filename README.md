
# Pastry Shop Catalog & Cart (Python Mini Project)

A simple **command-line** app to browse an 8-item pastry catalog, add items to a cart, and generate a **final bill** with optional discount and tax. Saves a TXT receipt into `receipts/`.

## Run (PyCharm)
1. Open the folder `pastry_shop_cart_project` in PyCharm.
2. Right-click `src` → **Mark Directory as** → **Sources Root**.
3. Right-click `src/app.py` → **Run 'app'**.

## Run (Terminal)
```bash
cd pastry_shop_cart_project
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python src/app.py
```

## Customize
- Edit prices/names in `data/catalog.json`.
- Change shop info in `src/app.py` (`SHOP`).
- Default tax in `src/app.py` (`DEFAULT_TAX`).
