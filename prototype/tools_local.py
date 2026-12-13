from orders import track_order

TOOLS = {"track_order": track_order}


def invoke(name, arguments):
    if name not in TOOLS:
        return {"error": "unknown_tool"}
    if set(arguments) != {"order_id"}:
        return {"error": "invalid_arguments"}
    if not isinstance(arguments["order_id"], str):
        return {"error": "invalid_arguments"}
    return TOOLS[name](arguments["order_id"])


if __name__ == "__main__":
    assert invoke("track_order", {"order_id": "ORD-1001"})["status"] == "in transit"
    assert invoke("track_order", {"order_id": 1001}) == {"error": "invalid_arguments"}
    assert invoke("lookup_order", {}) == {"error": "unknown_tool"}
    assert invoke("track_order", {}) == {"error": "invalid_arguments"}
    assert invoke("track_order", {"order_id": "ORD-1001", "price": 5}) == {
        "error": "invalid_arguments"
    }
    print("五条工具调用用例通过")
