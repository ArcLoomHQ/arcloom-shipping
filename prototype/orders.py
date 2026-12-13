ORDER_STATUS = {
    "ORD-1001": "in transit",
    "ORD-1002": "delivered",
}


def track_order(order_id):
    status = ORDER_STATUS.get(order_id)
    return {"order_id": order_id, "found": status is not None, "status": status}


if __name__ == "__main__":
    assert track_order("ORD-1001") == {
        "order_id": "ORD-1001", "found": True, "status": "in transit"
    }
    assert track_order("ORD-9999") == {
        "order_id": "ORD-9999", "found": False, "status": None
    }
    print("两条用例通过")
