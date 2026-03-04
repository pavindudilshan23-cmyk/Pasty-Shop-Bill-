import unittest
from pastry.billing import compute_totals
from pastry.cart import CartItem

class BillingTests(unittest.TestCase):
    def test_totals(self):
        items = [
            CartItem('P01','Chicken Puff',240.0,2),
            CartItem('P02','Veg Puff',200.0,1)
        ]
        t = compute_totals(items, discount_pct=10.0, tax_pct=15.0)
        self.assertAlmostEqual(t['subtotal'], 680.0)
        self.assertAlmostEqual(t['discount'], 68.0)
        self.assertAlmostEqual(t['tax'], 91.8)
        self.assertAlmostEqual(t['grand_total'], 703.8)

if __name__ == '__main__':
    unittest.main()
