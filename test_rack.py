import unittest
from rack_check import compare


class RackTest(unittest.TestCase):
    def setUp(self):
        self.base = {"a": {"mtu": 9000, "rx_errors": 10}}

    def test_stable(self):
        self.assertEqual(compare(self.base, self.base), [])

    def test_reset(self):
        self.assertIn("reset", compare(self.base, {"a": {"mtu": 9000, "rx_errors": 1}})[0][1])

    def test_inventory(self):
        self.assertIn("missing", compare(self.base, {})[0][1])
        self.assertIn("new host", compare({}, self.base)[0][1])

    def test_independent_changes(self):
        result = compare(self.base, {"a": {"mtu": 1500, "rx_errors": 17}})
        self.assertEqual(result, [("a", "MTU changed 9000 -> 1500"), ("a", "RX errors increased by 7")])
