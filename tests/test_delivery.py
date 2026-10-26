import sys, os, unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))
from delivery import calculate_delivery_cost


class TestDelivery(unittest.TestCase):
    # валидация
    def test_weight_min(self):      self.assertEqual(calculate_delivery_cost(0.05, 100, "обычный")[0], -1)
    def test_weight_max(self):      self.assertEqual(calculate_delivery_cost(51.0, 100, "обычный")[0], -1)
    def test_weight_ok_min(self):   self.assertNotEqual(calculate_delivery_cost(0.1, 100, "обычный")[0], -1)
    def test_weight_ok_max(self):   self.assertNotEqual(calculate_delivery_cost(50.0, 100, "обычный")[0], -1)
    def test_distance_zero(self):   self.assertEqual(calculate_delivery_cost(1.0, 0, "обычный")[0], -1)
    def test_distance_max(self):    self.assertEqual(calculate_delivery_cost(1.0, 5001, "обычный")[0], -1)
    def test_distance_ok_min(self): self.assertNotEqual(calculate_delivery_cost(1.0, 1, "обычный")[0], -1)
    def test_distance_ok_max(self): self.assertNotEqual(calculate_delivery_cost(1.0, 5000, "обычный")[0], -1)
    def test_bad_type(self):        self.assertEqual(calculate_delivery_cost(1.0, 100, "стеклянный")[0], -1)
    def test_empty_type(self):      self.assertEqual(calculate_delivery_cost(1.0, 100, "")[0], -1)

    # цена
    def test_base_min(self):        self.assertEqual(calculate_delivery_cost(0.1, 1, "обычный")[0], 205)
    def test_base_10km(self):       self.assertEqual(calculate_delivery_cost(1.0, 10, "обычный")[0], 250)
    def test_base_100km(self):      self.assertEqual(calculate_delivery_cost(1.0, 100, "обычный")[0], 700)

    # вес
    def test_w_5_no_coef(self):     self.assertEqual(calculate_delivery_cost(5.0, 100, "обычный")[0], 700)
    def test_w_5_1_coef(self):      self.assertEqual(calculate_delivery_cost(5.1, 100, "обычный")[0], 840)
    def test_w_19_9_coef(self):     self.assertEqual(calculate_delivery_cost(19.9, 100, "обычный")[0], 840)
    def test_w_20_coef(self):       self.assertEqual(calculate_delivery_cost(20.0, 100, "обычный")[0], 1050)
    def test_w_50_coef(self):       self.assertEqual(calculate_delivery_cost(50.0, 100, "обычный")[0], 1050)
    def test_w_5_boundary_bug(self):self.assertEqual(calculate_delivery_cost(5.0, 100, "обычный")[0], 840)

    # тип
    def test_fragile(self):         self.assertEqual(calculate_delivery_cost(1.0, 100, "хрупкий")[0], 1000)
    def test_dangerous(self):       self.assertEqual(calculate_delivery_cost(1.0, 100, "опасный")[0], 1700)
    def test_normal(self):          self.assertEqual(calculate_delivery_cost(1.0, 100, "обычный")[0], 700)

    # --- Срочность (Express) ---
    def test_express_more(self):
        normal, _ = calculate_delivery_cost(1.0, 100, "обычный", False)
        express, _ = calculate_delivery_cost(1.0, 100, "обычный", True)
        self.assertGreater(express, normal)
    def test_express_halves_bug(self):
        normal, _ = calculate_delivery_cost(1.0, 100, "обычный", False)
        express, _ = calculate_delivery_cost(1.0, 100, "обычный", True)
        self.assertEqual(express, int(normal * 0.5))

    # даты
    def test_date_499km(self):      self.assertEqual(calculate_delivery_cost(1.0, 499, "обычный")[1], "2026-09-04")
    def test_date_500km(self):      self.assertEqual(calculate_delivery_cost(1.0, 500, "обычный")[1], "2026-09-04")
    def test_date_1000km(self):     self.assertEqual(calculate_delivery_cost(1.0, 1000, "обычный")[1], "2026-09-05")
    def test_date_5000km(self):     self.assertEqual(calculate_delivery_cost(1.0, 5000, "обычный")[1], "2026-09-13")
    def test_date_express_short_bug(self): self.assertEqual(calculate_delivery_cost(1.0, 499, "обычный", True)[1], "2026-09-04")
    def test_date_express_1000km(self):    self.assertEqual(calculate_delivery_cost(1.0, 1000, "обычный", True)[1], "2026-09-04")

    # комбинирование
    def test_fragile_express(self): self.assertEqual(calculate_delivery_cost(1.0, 1000, "хрупкий", True)[0], 2750)
    def test_danger_heavy_express(self): self.assertEqual(calculate_delivery_cost(25.0, 100, "опасный", True)[0], 1025)
    def test_return_tuple(self):
        res = calculate_delivery_cost(1.0, 100, "обычный")
        self.assertIsInstance(res, tuple)
        self.assertEqual(len(res), 2)


if __name__ == "__main__":
    unittest.main()