import unittest

from display import reception_label


class DisplayTest(unittest.TestCase):
    def test_boundaries(self):
        for minute, expected in ((599, "受付終了"), (600, "受付中"),
                                 (1079, "受付中"), (1080, "受付終了")):
            with self.subTest(minute=minute):
                self.assertEqual(reception_label(minute), expected)

    def test_midday_and_midnight(self):
        self.assertEqual(reception_label(720), "受付中")
        self.assertEqual(reception_label(0), "受付終了")
