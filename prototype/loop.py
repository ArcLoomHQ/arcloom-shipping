from decisions import decide
from tools_local import invoke


def run(order_id, max_steps=3):
    history = []
    for step in range(1, max_steps + 1):
        action = decide(order_id, history)
        print("step", step, action["kind"])
        if action["kind"] == "reply":
            return action["text"]
        observation = invoke(action["name"], action["arguments"])
        history.append(observation)
    return "step_limit"


if __name__ == "__main__":
    assert run("ORD-1001") == "in transit"
    assert run("ORD-9999") == "查无此单"
    assert run(None) == "请提供订单号"
    assert run("ORD-1001", max_steps=1) == "step_limit"
    print("四条循环用例通过")
