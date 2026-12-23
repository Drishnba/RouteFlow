import unittest
from routeflow.app import Application

class RouteRegressionTests(unittest.TestCase):
    def setUp(self): self.app = Application()

    def test_same_route_different_service_has_different_quote(self):
        self.assertEqual(self.app.quotes.quote("north", 2, "standard"), 200)
        self.assertEqual(self.app.quotes.quote("north", 2, "express"), 400)

    def test_same_route_different_service_booking_amounts(self):
        a = self.app.bookings.confirm("north", 2, "standard")
        b = self.app.bookings.confirm("north", 2, "express")
        self.assertEqual((a["amount"], b["amount"]), (200, 400))

    def test_tariff_update_affects_next_quote_without_restart(self):
        self.assertEqual(self.app.quotes.quote("north", 2, "standard"), 200)
        self.app.tariffs.update("north", 120)
        self.assertEqual(self.app.quotes.quote("north", 2, "standard"), 240)

    def test_confirmed_amount_is_immutable_in_receipt(self):
        order = self.app.bookings.confirm("south", 3, "standard")
        self.app.tariffs.update("south", 150)
        self.assertEqual(self.app.receipts.receipt(order["number"])["amount"], 240)

    def test_weight_must_be_positive_integer(self):
        for value in (0, -1, 1.5, True, "2"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.app.bookings.confirm("north", value, "standard")

    def test_unknown_zone_is_rejected(self):
        with self.assertRaises(ValueError): self.app.bookings.confirm("west", 2, "standard")

    def test_dispatch_lanes_remain_distinct(self):
        standard = self.app.bookings.confirm("north", 1, "standard")
        express = self.app.bookings.confirm("north", 1, "express")
        self.assertEqual(self.app.dispatch.lane(self.app.store.get(standard["number"])), "regular")
        self.assertEqual(self.app.dispatch.lane(self.app.store.get(express["number"])), "priority")

if __name__ == "__main__": unittest.main()
