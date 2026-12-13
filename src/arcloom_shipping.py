"""A deterministic shipping domain that exercises the public harness interfaces."""

import re
from typing import Mapping, Optional

from arcloom.contracts import (
    Argument, Context, Decision, Feedback, FinishCheck, Observation, Reply, State,
    Tool, ToolCall, ToolFailure, ToolInvocation, ToolSpec,
)
from arcloom.profiles import Profile

SHIPPING_INSTRUCTIONS = (
    "Use track_order to look up shipping status before answering. "
    "Ask for the order ID if it is missing. Demo IDs have the format ORD-1234."
)
ORDER_STATUS = {"ORD-1001": "in transit", "ORD-1002": "delivered"}
TRACK_ORDER = ToolSpec(
    "track_order",
    "Look up the current shipping status of an order.",
    (Argument("order_id", str, "An order ID such as ORD-1001."),),
)


def shipping_tool(timeout_on_first_attempt: bool = False) -> Tool:
    def execute(
        arguments: Mapping[str, object], invocation: ToolInvocation,
    ) -> Mapping[str, object]:
        if timeout_on_first_attempt and invocation.attempt == 1:
            raise ToolFailure("timeout", retryable=True)
        order_id = str(arguments["order_id"])
        status = ORDER_STATUS.get(order_id)
        return {"order_id": order_id, "found": status is not None, "status": status}

    version = "fixture-timeout@1" if timeout_on_first_attempt else "fixture@1"
    return Tool(TRACK_ORDER, version, execute)


class ShippingModel:
    def __init__(self, premature_reply: bool = False) -> None:
        self.premature_reply = premature_reply
        self.name = "mock-premature-reply@1" if premature_reply else "mock-shipping@1"

    def decide(self, context: Context) -> Decision:
        match = re.search(r"\bORD-\d{4}\b", context.task.request, re.IGNORECASE)
        if match is None and re.search(
            r"\b(?:that|same) order\b|刚才那单|上一单", context.task.request, re.IGNORECASE,
        ):
            for message in reversed(context.messages):
                if message.role == "user":
                    match = re.search(r"\bORD-\d{4}\b", message.content, re.IGNORECASE)
                    if match:
                        break
        if match is None:
            return Decision(Reply("Please provide the order ID (for example, ORD-1001).", "needs_input"))
        order_id = match.group().upper()
        if self.premature_reply and not context.history:
            return Decision(Reply(f"Order {order_id} has been delivered."))

        for entry in reversed(context.history):
            if isinstance(entry, Observation) and entry.tool == TRACK_ORDER.name:
                if entry.result is None:
                    return Decision(Reply(f"I could not confirm the shipping status for {order_id}.", "failed"))
                if not entry.result["found"]:
                    return Decision(Reply(f"I could not find order {order_id}."))
                return Decision(Reply(f"Order {order_id} is {entry.result['status']}."))

        return Decision(ToolCall(TRACK_ORDER.name, {"order_id": order_id}))


def check_tracking_evidence(state: State, reply: Reply) -> Optional[Feedback]:
    if reply.status != "completed":
        return None
    for entry in state.history:
        if isinstance(entry, Observation) and entry.tool == TRACK_ORDER.name and entry.result is not None:
            return None
    return Feedback("Look up the order before completing this task.")


REQUIRE_TRACKING = FinishCheck("require-tracking-evidence@1", check_tracking_evidence)
SHIPPING_PROFILE = Profile("shipping@1", ShippingModel(), (shipping_tool(),))
