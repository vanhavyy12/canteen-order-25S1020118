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

    def test_xem_gio_hang_trong(self):
        self.assertEqual(app.xem_gio_hang(), 0)

    def test_xem_gio_hang_co_mon(self):
        app.them_vao_gio("M01", 2)  # 30000
        app.them_vao_gio("M03", 1)  # 5000
        self.assertEqual(app.xem_gio_hang(), 35000)


if __name__ == "__main__":
    unittest.main()