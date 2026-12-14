import unittest
import app


class TestCanteenOrder(unittest.TestCase):
    def setUp(self):
        app.gio_hang.clear()
        app.mon[0]["con_lai"] = 10
        app.mon[1]["con_lai"] = 5
        app.mon[2]["con_lai"] = 20

    def test_them_vao_gio_hop_le(self):
        self.assertTrue(app.them_vao_gio("M01", 2))
        self.assertTrue(app.them_vao_gio("M01", 3))
        self.assertEqual(app.gio_hang["M01"], 5)

    def test_them_vao_gio_loi(self):
        self.assertFalse(app.them_vao_gio("M99", 1))
        self.assertFalse(app.them_vao_gio("M01", 11))
        self.assertEqual(app.gio_hang, {})


if __name__ == "__main__":
    unittest.main()