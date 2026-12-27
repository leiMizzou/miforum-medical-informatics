# 医院检验报告更正后，旧回执能证明新版送达吗？

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

不能。更正报告发出后，旧回执仍只对应初版。按消息编号核对，两条回执可能只覆盖两条消息中的一条。即使两条消息都有回执，接收系统也可能拒绝更正版。

09:00 给初版 R1 发送 M1，09:10 给更正版 R2 发送 M2。发送记录有两条，编号不同。以下三组回执互相独立，不要把六行放在一起计数。

固定 09:02 的回执为 M1 ok，只改 09:12 的回执。先把消息编号从 M1 改成 M2，回执覆盖率从 1/2 升到 2/2。再把 M2 的状态改成 fatal-error，系统成功处理的消息就从两条降到一条。三种情形都没有 R2 的阅读记录。

打开 [responses.csv](responses.csv)，按 scenario 分组。在每组中，先数 identifier 有几个不同值，再只看 code 为 ok 的行重数一次。两项都除以 2。最后一列填写“未知”，因为没有提供阅读事件。

| 组 | 09:12 的回执 | 有回执 | 处理成功 | R2 已读 |
| --- | --- | --- | --- | --- |
| A | M1 ok | 1/2 | 1/2 | 未知 |
| B | M2 ok | 2/2 | 2/2 | 未知 |
| C | M2 fatal-error | 2/2 | 1/2 | 未知 |

用 Python 3.8 或更新版本在本目录运行 [程序](receipts.py) 和 [测试](test_receipts.py)。无需安装第三方包。

```bash
python3 receipts.py
python3 -m unittest test_receipts
```

把 C 组第二行的 fatal-error 改成 transient-error，再运行脚本。计数一样，这次表示暂时出错。还原 CSV 后运行六项测试。

本例只取 FHIR R4 的两个字段。用 MessageHeader.response.identifier 匹配原消息的 MessageHeader.id，再查 response.code。ok 表示系统已接受消息并处理成功，fatal-error 表示因消息内容有问题而拒收。表中两项比例都以发出的两条不同消息为分母，按消息编号去重。是否有人读过报告，需另查阅读记录。

所有记录均为虚构。CSV 只摘取回执的关键字段，不是可直接交换的 FHIR 消息。统计方法仅适用于本练习。

[MessageHeader.response.identifier](https://hl7.org/fhir/R4/messageheader-definitions.html#MessageHeader.response.identifier) · [Response codes](https://hl7.org/fhir/R4/codesystem-response-code.html)

[官网原题与对照表](https://beta.miforum.net.cn/medical-informatics/knowledge/report-delivery#replay)
