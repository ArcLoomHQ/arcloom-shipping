# arcloom-shipping

模拟模型遇到“刚才那单”“上一单”或 `that order` 等明确追问时，从 `Context.messages` 的最近一条带单号的用户消息取回编号。当前请求中的编号优先。每个新任务仍重新查询当下的物流状态。

离线订单查询与物流 Profile。通过 `from arcloom_shipping import SHIPPING_PROFILE` 取得配置，传给 `SHIPPING_PROFILE.build().run(task)`。`shipping_tool(timeout_on_first_attempt=True)` 可复现临时故障。

## 安装和验证

Python 3.9+。在当前仓库根目录运行。下列命令假设依赖仓库已按原名检出到同级目录。

```shell
python -m pip install ../arcloom .
python -m unittest discover -s tests -v
```

[ArcLoom 核心](https://github.com/ArcLoomHQ/arcloom)
