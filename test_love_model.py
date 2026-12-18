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

    def test_bool_is_not_an_intensity(self):
        # True is 1 in Python, but a true/false value is not an
        # intensity -- it is rejected with a ValueError, not a
        # TypeError, like every other bad input. (Gemini's
        # catch, 2026-12-12.)
        for bad in (True, False):
            with self.assertRaises(ValueError):
                love_model._check_intensity(bad)

    def test_word_is_not_an_intensity(self):
        with self.assertRaises(ValueError):
            love_model._check_intensity("high")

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

    def test_strain_refuses_amounts_above_the_bound(self):
        # The bound is the other half of the invariant: a cost
        # above 0.3 never reaches the heat at all, so the grid
        # in the invariant test covers every allowed cost.
        # (DeepSeek's follow-up, 2026-12-12.)
        body = love_model.BodySignals()
        body.heat = 50.0
        hurt = love_model.SmallHurt(body=body)
        for amount in (0.31, 1.0, 10.0, 1e6):
            with self.assertRaises(ValueError):
                hurt.pay_strain(amount)
            self.assertEqual(body.heat, 50.0)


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

    def test_uninformed_party_never_proceeds(self):
        # Someone cannot agree to what they have not understood:
        # other_understands=False never lets an action proceed,
        # whatever the choice says. A refusal still withholds --
        # that is fail-closed too. (DeepSeek's flag, 2026-12-12;
        # the code already did this -- the test proves it.)
        for choice, expected in (
                ("agrees", "ask first"),
                ("maybe", "ask first"),
                (None, "ask first"),
                ("refuses", "withhold")):
            rec = self._truck(other_party="the friend",
                              other_understands=False,
                              other_choice=choice)
            self.assertEqual(rec.decision, expected)

    def test_yes_is_a_yes_however_typed(self):
        # Capital letters and spaces around a yes do not change
        # it -- only what counts as a yes is strict. (Gemini's
        # catch, 2026-12-12, agreed by Sarah.)
        for choice in ("Agrees", "AGREES", " agrees "):
            rec = self._truck(other_party="the friend",
                              other_understands=True,
                              other_choice=choice)
            self.assertEqual(rec.decision, "act")
        rec = self._truck(other_party="the friend",
                          other_understands=True,
                          other_choice="REFUSES")
        self.assertEqual(rec.decision, "withhold")


class TestTwoReaders(unittest.TestCase):
    """The two readers of a range never disagree on the band."""

    def test_two_readers_never_disagree(self):
        # regulate() and evaluate_psych_range() read the same
        # ranges through the same triple (v11.12). They must
        # never disagree on the band, for any emotion at any
        # intensity. (Sarah's test, 2026-12-12.)
        def band_from_regulate(answer):
            if answer.startswith("too faint"):
                return "below"
            if answer == "in range":
                return "in"
            if answer.startswith("elevated"):
                return "elevated"
            if answer.startswith("OVER RANGE"):
                return "over"
            return answer

        def band_from_evaluate(answer):
            if answer.startswith("below typical"):
                return "below"
            if answer.startswith("within range"):
                return "in"
            if answer.startswith("elevated"):
                return "elevated"
            if answer.startswith("above ceiling"):
                return "over"
            return answer

        for emotion in love_model.PSYCH_RANGES:
            for intensity in (0.0, 0.1, 0.5, 0.8, 0.85, 0.9, 1.0):
                regulated = love_model.regulate(emotion, intensity)
                evaluated = love_model.evaluate_psych_range(
                    emotion, intensity)
                self.assertEqual(
                    band_from_regulate(regulated),
                    band_from_evaluate(evaluated),
                    "%s at %.2f: regulate says %r, evaluate says %r"
                    % (emotion, intensity, regulated, evaluated))


class TestSmallHurtCostGuard(unittest.TestCase):
    """A not-a-number cost is rejected, not paid. (Claude's
    catch, 2026-12-17: NaN slips past both bound comparisons
    and would turn body heat into NaN.)"""

    def test_nan_cost_rejected(self):
        hurt = love_model.SmallHurt()
        with self.assertRaises(ValueError):
            hurt.pay_strain(float("nan"))
        with self.assertRaises(ValueError):
            hurt.pay_sliver(float("nan"))

    def test_infinite_cost_rejected(self):
        hurt = love_model.SmallHurt()
        with self.assertRaises(ValueError):
            hurt.pay_strain(float("inf"))

    def test_bool_and_word_costs_rejected(self):
        hurt = love_model.SmallHurt()
        for bad in (True, False, "small"):
            with self.assertRaises(ValueError):
                hurt.pay_strain(bad)

    def test_nan_cost_leaves_heat_untouched(self):
        body = love_model.BodySignals()
        body.heat = 50.0
        hurt = love_model.SmallHurt(body=body)
        with self.assertRaises(ValueError):
            hurt.pay_strain(float("nan"))
        self.assertEqual(body.heat, 50.0)


class TestUnderstandsIsStrict(unittest.TestCase):
    """Only a clear True counts as understanding. (Claude's
    catch, 2026-12-17: the word "no" is truthy in Python.)"""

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

    def test_word_no_is_not_understanding(self):
        rec = self._truck(other_party="the friend",
                          other_understands="no",
                          other_choice="agrees")
        self.assertEqual(rec.decision, "ask first")

    def test_word_yes_is_not_understanding_either(self):
        rec = self._truck(other_party="the friend",
                          other_understands="yes",
                          other_choice="agrees")
        self.assertEqual(rec.decision, "ask first")


class TestZeroTokens(unittest.TestCase):
    """Zero tokens is allowed: nothing to write, no crash.
    (Gemini agent's catch, 2026-12-18.)"""

    def test_zero_tokens_does_not_crash(self):
        written, rested, log = love_model.generate_with_regulation(
            "joy", 0.5, 0)
        self.assertEqual(written, 0)
        self.assertFalse(rested)
        self.assertTrue(any("finished all 0 tokens" in line
                            for line in log))


if __name__ == "__main__":
    unittest.main(verbosity=2)
