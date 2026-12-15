import unittest
from foundation.allocator import allocate

class Allocation(unittest.TestCase):
    def test_bounds(self):
        args = dict(budget_cents=67500, settled_cents=0, pending_cents=0,
                    capacity_units=10000, forecast_cents=1350000,
                    membership_valid=True, policy_verified=True, accounting_fresh=True)
        self.assertEqual(allocate(**args)["proposed_units"],500)
        self.assertEqual(allocate(**(args | {"pending_cents": 67400}))["proposed_units"],0)
        for key in ("membership_valid","policy_verified","accounting_fresh"):
            self.assertEqual(allocate(**(args | {key:False}))["proposed_units"],0)
        self.assertFalse(allocate(**args)["activation_authorized"])
        with self.assertRaises(ValueError):
            allocate(**(args | {"pending_cents":-1}))
