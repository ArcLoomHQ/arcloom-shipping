import unittest

from arcloom import Harness
from arcloom.contracts import Task
from arcloom_shipping import REQUIRE_TRACKING, ShippingModel, shipping_tool


SHIP_TASK = Task("shipping", "Where is ORD-1001?")


class ShippingTests(unittest.TestCase):
    def test_status_and_missing_record_are_observable(self):
        harness = Harness(ShippingModel(), (shipping_tool(),))
        known = harness.run(SHIP_TASK)
        missing = harness.run(Task("absent", "Where is ORD-9999?"))
        self.assertEqual((known.steps, known.tool_calls), (2, 1))
        self.assertEqual(known.state.history[0].result["status"], "in transit")
        self.assertEqual(missing.status, "completed")
        self.assertFalse(missing.state.history[0].result["found"])

    def test_check_can_be_inserted_before_finishing(self):
        events = []
        harness = Harness(
            ShippingModel(premature_reply=True), (shipping_tool(),),
            finish_checks=(REQUIRE_TRACKING,), trace=events.append,
        )
        result = harness.run(SHIP_TASK)
        self.assertEqual(result.answer, "Order ORD-1001 is in transit.")
        self.assertEqual(result.tool_calls, 1)
        checks = [event.details["accepted"] for event in events if event.kind == "finish_checked"]
        self.assertEqual(checks, [False, True])

    def test_needs_input_does_not_force_a_tool_call(self):
        result = Harness(
            ShippingModel(), (shipping_tool(),), finish_checks=(REQUIRE_TRACKING,),
        ).run(Task("missing-id", "Where is my order?"))
        self.assertEqual(result.status, "needs_input")
        self.assertEqual(result.tool_calls, 0)
