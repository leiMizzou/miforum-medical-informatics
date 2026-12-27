# 07/07 · 报告送达 · Report delivery

[蜜蜂会 MiForum](../README.md) · [繁體中文](../README.zh-Hant.md) · [English](../README.en.md)

## 旧版报告的回执又来一次，能证明更正版已送达吗？

[医院检验报告更正后，旧回执能证明新版送达吗？](https://beta.miforum.net.cn/medical-informatics/knowledge/report-delivery)

舊版報告的回執又來一次，能證明更正版已送達嗎？

[醫院檢驗報告更正後，舊回覆能證明新版已送達嗎？](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/report-delivery)

Does a repeated receipt for an old report cover its correction?

[Can an old receipt confirm delivery of a corrected lab report?](https://beta.miforum.net.cn/en/medical-informatics/knowledge/report-delivery)

## 动手验证 · 實作 · Try it

数据均为虚构。下载仓库后，在 [knowledge_lab.py](../knowledge_lab.py) 所在目录用 Python 3.8+ 运行下方代码。

資料均為虛構。下載儲存庫後，請在程式所在目錄執行下方程式碼。

All inputs are synthetic. Run the following code from the repository root with Python 3.8 or later. No external packages are required.

```python
from knowledge_lab import delivery

messages = {"m1": "v1", "m2": "v2"}
events = [("m1", "received"), ("m2", "sent")]
for extra in [("m1", "received"), ("m2", "received")]:
    v2 = delivery(messages, events + [extra])["v2"]
    print("received" in v2, "viewed" in v2)
```

## 运行结果 · 執行結果 · Expected output

```text
False False
True False
```

两列分别检查更正版有没有接收记录和阅读记录。只有 m2 的回执能证明更正版被接收。两次都缺少阅读证据。

兩欄分別檢查更正版有沒有接收紀錄和閱讀紀錄。只有 m2 的回執能證明更正版被接收。兩次都缺少閱讀證據。

The two flags test for evidence of receipt and viewing of revision 2. Only a receipt for m2 changes the first flag. Neither run proves anyone read it.

[核对两项结论](../labs/claim-evidence/README.md) · [核對兩項結論](../labs/claim-evidence/README.zh-Hant.md) · [Check both claims](../labs/claim-evidence/README.en.md)

[两条消息都有回执，更正报告为什么仍会被拒收？](../labs/report-receipts/README.md)

[兩則訊息都收到回覆，更正報告為什麼仍會被拒收？](../labs/report-receipts/README.zh-Hant.md)

[Why can both messages get responses if the correction was rejected?](../labs/report-receipts/README.en.md)

[全部练习](../README.md) · [全部練習](../README.zh-Hant.md) · [All seven labs](../README.en.md)
