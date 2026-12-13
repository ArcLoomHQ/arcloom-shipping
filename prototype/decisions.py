def decide(order_id, history):
    if not order_id:
        return {"kind": "reply", "status": "needs_input", "text": "请提供订单号"}
    if not history:
        return {
            "kind": "tool",
            "name": "track_order",
            "arguments": {"order_id": order_id},
        }

    latest = history[-1]
    if "error" in latest:
        return {"kind": "reply", "status": "failed", "text": "暂时无法查单"}
    if not latest["found"]:
        return {"kind": "reply", "status": "completed", "text": "查无此单"}
    return {"kind": "reply", "status": "completed", "text": latest["status"]}


if __name__ == "__main__":
    from tools_local import invoke

    first = decide("ORD-1001", [])
    print(first)
    result = invoke(first["name"], first["arguments"])
    second = decide("ORD-1001", [result])
    print(second)

    assert second["text"] == "in transit"
    assert decide(None, [])["status"] == "needs_input"
    missing = invoke("track_order", {"order_id": "ORD-9999"})
    assert decide("ORD-9999", [missing])["text"] == "查无此单"
    rejected = invoke("track_order", {"order_id": 1001})
    assert decide("ORD-1001", [rejected])["status"] == "failed"
