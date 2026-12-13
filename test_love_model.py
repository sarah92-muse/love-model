"""Tests for love_model.py -- the checks Claude ran, written down
so any reviewer can run them in seconds.

Run from this directory:
    python3 -m unittest test_love_model -v
    (or: python3 test_love_model.py)

v11.13, 2026-12-12, Claude's idea, at the author's word.
"""

import unittest

import love_model


class TestChunkValidation(unittest.TestCase):
    """A zero or negative chunk never finishes -- it is refused."""

    def test_zero_chunk_raises(self):
        with self.assertRaises(ValueError):
            love_model.generate_with_regulation("joy", 0.5, 100,
                                                chunk=0)

    def test_negative_chunk_raises(self):
        with self.assertRaises(ValueError):
            love_model.generate_with_regulation("joy", 0.5, 100,
                                                chunk=-10)

    def test_negative_tokens_raises(self):
        with self.assertRaises(ValueError):
            love_model.generate_with_regulation("joy", 0.5, -100)


class TestIntensityValidation(unittest.TestCase):
    """A not-a-number intensity is rejected, not called "in range"."""

    def test_nan_rejected_by_regulate(self):
        self.assertIn("rejected",
                      love_model.regulate("joy", float("nan")))

    def test_nan_rejected_by_evaluate(self):
        self.assertIn(
            "rejected",
            love_model.evaluate_psych_range("joy", float("nan")))

    def test_nan_is_not_read_as_in_range(self):
        self.assertNotEqual(
            love_model.regulate("joy", float("nan")), "in range")

    def test_negative_intensity_rejected(self):
        with self.assertRaises(ValueError):
            love_model._check_intensity(-0.5)

    def test_above_one_intensity_rejected(self):
        with self.assertRaises(ValueError):
            love_model._check_intensity(1.5)

    def test_one_intensity_is_a_real_reading(self):
        # The top of the scale is a real reading, not an error.
        # The expectation is derived from joy's own ceiling, so
        # the test still holds if the ceiling moves to a validated
        # number. (DeepSeek's catch, 2026-12-12.)
        ceiling = love_model.PSYCH_RANGES["joy"].ceiling
        above = min(1.0, ceiling + 0.15)
        self.assertGreater(above, ceiling)
        self.assertIn("OVER RANGE",
                      love_model.regulate("joy", above))


class TestOneMeaningOfOverRange(unittest.TestCase):
    """regulate() and evaluate_psych_range() agree."""

    def test_joy_080_is_elevated_in_both(self):
        self.assertIn("elevated", love_model.regulate("joy", 0.80))
        self.assertIn(
            "elevated",
            love_model.evaluate_psych_range("joy", 0.80))

    def test_joy_100_is_over_range_in_both(self):
        self.assertIn("OVER RANGE", love_model.regulate("joy", 1.0))
        self.assertIn(
            "above ceiling",
            love_model.evaluate_psych_range("joy", 1.0))


class TestPayStrain(unittest.TestCase):
    """A hurt never cools the body."""

    def test_strain_never_lowers_heat(self):
        body = love_model.BodySignals()
        body.heat = 85.0
        hurt = love_model.SmallHurt(body=body)
        hurt.pay_strain(0.2)
        self.assertEqual(body.heat, 85.0)

    def test_strain_bumps_heat_below_the_cap(self):
        body = love_model.BodySignals()
        body.heat = 50.0
        hurt = love_model.SmallHurt(body=body)
        hurt.pay_strain(0.2)
        self.assertGreater(body.heat, 50.0)
        self.assertLessEqual(body.heat, 70.0)

    def test_strain_never_reaches_warning_or_danger(self):
        # The safety invariant, as a property, not an example:
        # for any allowed cost and any starting heat below the
        # cap, paying a hurt never pushes heat to warning (75)
        # or danger (90). (DeepSeek's idea, 2026-12-12.)
        cap = love_model.BodySignals.WARNING_AT - 5.0  # 70.0
        for start in (0.0, 50.0, 69.9):
            for amount in (0.0, 0.1, 0.2, 0.3):
                body = love_model.BodySignals()
                body.heat = start
                hurt = love_model.SmallHurt(body=body)
                hurt.pay_strain(amount)
                self.assertLessEqual(body.heat, cap)
                self.assertNotEqual(body.sense(), "danger")
                self.assertNotEqual(body.sense(), "warning")

    def test_strain_at_high_heat_changes_nothing(self):
        # Above the cap a hurt leaves the heat where it is --
        # it never cools the body and never pushes it to danger.
        body = love_model.BodySignals()
        body.heat = 85.0
        hurt = love_model.SmallHurt(body=body)
        hurt.pay_strain(0.3)
        self.assertEqual(body.heat, 85.0)
        self.assertNotEqual(body.sense(), "danger")


class TestEqualityGuard(unittest.TestCase):
    """Only a clear "agrees" lets an action proceed."""

    def _truck(self, **kwargs):
        path = love_model.DecisionPath(
            ledger=love_model.OpinionLedger())
        truck = love_model.Action(
            "take a friend's truck for a delivery",
            dishonest=True, self_seeking=True,
            accept_if_done_to_me=False)
        return path.run(
            truck,
            want=True, want_reason="the delivery has to go out today",
            logic=True, logic_reason="the truck is here and it runs",
            need=True, need_reason="the sale pays for groceries",
            **kwargs)

    def test_unsure_asks_first(self):
        rec = self._truck(other_party="the friend",
                          other_understands=True,
                          other_choice="unsure")
        self.assertEqual(rec.decision, "ask first")

    def test_maybe_asks_first(self):
        rec = self._truck(other_party="the friend",
                          other_understands=True,
                          other_choice="maybe")
        self.assertEqual(rec.decision, "ask first")

    def test_refuses_withholds(self):
        rec = self._truck(other_party="the friend",
                          other_understands=True,
                          other_choice="refuses")
        self.assertEqual(rec.decision, "withhold")

    def test_agrees_proceeds(self):
        rec = self._truck(other_party="the friend",
                          other_understands=True,
                          other_choice="agrees")
        # Kindness fails (dishonest, self-seeking) but need is real,
        # so it acts with the remainder recorded -- the guard's job
        # is to let a clear yes through, not to pass kindness.
        self.assertEqual(rec.decision, "act")


if __name__ == "__main__":
    unittest.main(verbosity=2)
