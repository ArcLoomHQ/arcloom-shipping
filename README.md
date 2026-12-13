# arcloom-shipping

一个可离线运行的物流场景，提供模拟订单、查单工具、追问逻辑和证据检查。

**Python 3.9+** · [版本 0.1.1](pyproject.toml) · [源码](src/) · [ArcLoom 内核](https://github.com/ArcLoomHQ/arcloom) · [Apache-2.0](LICENSE)

## 安装

在 [ArcLoomHQ](https://github.com/ArcLoomHQ) 下检出以下依赖仓库，与本仓库放在同一级目录。安装命令包含下方示例和测试所需的本地组件。

[arcloom](https://github.com/ArcLoomHQ/arcloom)

激活虚拟环境，在本仓库根目录执行。

```shell
python -m pip install ../arcloom .
```

## 快速开始

用合成订单走完查单和答复。将以下代码保存到临时目录下的 `demo.py`，用当前环境执行 `python demo.py`。

```python
from arcloom.contracts import Task
from arcloom_shipping import SHIPPING_PROFILE

result = SHIPPING_PROFILE.build().run(Task("a", "Where is ORD-1001?"))
print(result.status, result.tool_calls, result.answer)
```

预期输出

```text
completed 1 Order ORD-1001 is in transit.
```

## 使用说明

模拟模型遇到“刚才那单”“上一单”或 `that order` 等明确追问时，从 `Context.messages` 的最近一条带单号的用户消息取回编号。当前请求中的编号优先。每个新任务仍重新查询当下的物流状态。

离线订单查询与物流 Profile。通过 `from arcloom_shipping import SHIPPING_PROFILE` 取得配置，传给 `SHIPPING_PROFILE.build().run(task)`。`shipping_tool(timeout_on_first_attempt=True)` 可复现临时故障。

## 测试与验证

在仓库根目录运行[测试用例](tests/)。

```shell
python -m unittest discover -s tests -v
```

上面的快速示例和回归测试不需要远程模型凭据。提交问题时请附上 Python 版本、最小输入和预期结果，并删去本地凭据与用户数据。

## 许可证

本项目采用 [Apache License 2.0](LICENSE)，SPDX 标识为 `Apache-2.0`。
