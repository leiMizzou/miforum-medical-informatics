# 四条引用够不够？把一句话拆成两项来算

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

读一遍 [8 行虚构事件](events.csv)，先遮住下表。前四行对应同一天的报告，后四行记录一份文书的版本变化。所有时间都用同一时区。练习仅核对记录之间的关系。

## 试验一　有更正记录就能写“已确认”吗？

摘要写着“R17 在 14:20 更正，接收方已确认更正版”。第一项必须同时核对更正动作和时间，第二项须找到接收方对这一版的明确确认。分母是两项结论。引用条数多少都不会改变它。

| 引用 | 记录 | 14:20 更正 | 接收方确认 R17 V2 |
| --- | --- | --- | --- |
| A | R17 初稿 V1 | 无依据 | 无依据 |
| B | R17 V2 的更正事件 | 支持 | 无依据 |
| C | R18 V2 的确认事件 | 无依据 | 另一份报告 |
| D | R17 V2 的发送日志 | 无依据 | 仅发送 |

只有 B 支持第一项，得 1/2。把 C 改成 R17 V1 的确认，仍是 1/2。再把 C 改成接收方在 14:27 对 R17 V2 的明确确认，才是 2/2。缺少依据时，将第二项改成“目前的记录不足以证明接收方已确认更正版”。重复引用 B 也不会多得一分。

## 试验二　最新版本一定对应签署事件吗？

签署事件 S1 指向文书 NOTE 的 V2，09:12 又保存了 V3。按最后保存时间会选到 V3。沿 S1 的文书和版本号查找，结果仍是 V2。去掉 N2 再试，应报告“无法定位”，不退回到最新版本。

这组模拟记录只用于定位版本。它不能判定签名是否真实、是否具有法律效力，或哪种归档流程适用于某家医院。

## 本地验证

下载 [事件表](events.csv)、[核对程序](evidence.py) 和 [九项测试](test_evidence.py)，放到同一目录后进入该目录。使用 Python 3.8 或以上版本。无需联网。

```sh
python3 evidence.py
python3 -m unittest -v test_evidence
```

```text
Evidence: B / - (1/2)
Evidence: B / - (1/2)
Evidence: B / C (2/2)
S1 -> V2
```

斜线左、右分别列出两项结论的支持记录。短横线表示没有匹配到依据。程序把 `recipient_confirmed` 定义为接收方的明确确认，并要求时间不早于 14:20。普通技术应答单独记为 `transport_receipt`。

[原文 · 更正与确认](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/ai-grounding#replay) · [原文 · 初稿与签署稿](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/signed-draft#replay)

[HL7 FHIR R4 的响应标识](https://hl7.org/fhir/R4/messageheader-definitions.html#MessageHeader.response.identifier)可用于追到原消息，[来源记录的目标引用](https://hl7.org/fhir/R4/provenance-definitions.html#Provenance.target)可以指向具体版本。CSV 和以上评分规则均为教学设计。
