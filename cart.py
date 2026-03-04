from dataclasses import dataclass
from typing import Dict, List

@dataclass
class CartItem:
    code: str
    name: str
    unit_price: float
    qty: int

    @property
    def total(self) -> float:
        return round(self.unit_price * self.qty, 2)


class Cart:
    def __init__(self, catalog: List[dict]):
        self.catalog = {i['code']: i for i in catalog}
        self.items: Dict[str, CartItem] = {}

    def add(self, code: str, qty: int = 1):
        if code not in self.catalog:
            raise ValueError(f'Unknown code: {code}')
        if qty <= 0:
            return
        item = self.catalog[code]
        if code in self.items:
            self.items[code].qty += qty
        else:
            self.items[code] = CartItem(code, item['name'], float(item['price']), qty)

    def remove(self, code: str):
        self.items.pop(code, None)

    def clear(self):
        self.items.clear()

    def list_items(self) -> List[CartItem]:
        return list(self.items.values())

    def is_empty(self) -> bool:
        return not self.items
