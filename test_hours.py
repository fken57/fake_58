import unittest

from hours import is_open


class HoursTest(unittest.TestCase):
    def test_opening(self):
        self.assertFalse(is_open(599))
        self.assertTrue(is_open(600))

    def test_closing(self):
        self.assertTrue(is_open(1079))
        self.assertFalse(is_open(1080))
