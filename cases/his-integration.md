# 05/07 · HIS 集成 · HIS integration

[蜜蜂会 MiForum](../README.md) · [繁體中文](../README.zh-Hant.md) · [English](../README.en.md)

## 两条申请同时在队列里，重复撤销 A17 会误删 B23 吗？

[医院信息系统（HIS）集成如何验收？](https://beta.miforum.net.cn/medical-informatics/knowledge/his-integration)

兩筆申請同時在佇列裡，重複撤銷 A17 會誤刪 B23 嗎？

[醫院資訊系統（HIS）整合如何驗收？](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/his-integration)

Can cancelling A17 twice remove a different request?

[Testing a hospital information system integration](https://beta.miforum.net.cn/en/medical-informatics/knowledge/his-integration)

## 动手验证 · 實作 · Try it

数据均为虚构。下载仓库后，在 [knowledge_lab.py](../knowledge_lab.py) 所在目录用 Python 3.8+ 运行下方代码。

資料均為虛構。下載儲存庫後，請在程式所在目錄執行下方程式碼。

All inputs are synthetic. Run the following code from the repository root with Python 3.8 or later. No external packages are required.

```python
from knowledge_lab import worklist

start = [("submit", "A17"), ("submit", "A17"), ("submit", "B23")]
print(worklist(start))
print(worklist(start + [("cancel", "A17"), ("cancel", "A17")]))
```

## 运行结果 · 執行結果 · Expected output

```text
[1, 1, 2]
[1, 1, 2, 1, 1]
```

重发同一个申请号时，待办仍只有一条。加入 B23 后变为两条。重复撤销 A17，最后仍保留一条。此处按输入顺序处理，未模拟乱序。

重送同一個申請號時，待辦仍只有一筆。加入 B23 後變成兩筆。重複撤銷 A17，最後仍保留一筆。這裡按輸入順序處理，未模擬亂序。

Retries share an ID. B23 adds a second pending task and survives both cancellations of A17. The exercise assumes events arrive in order.

[全部练习](../README.md) · [全部練習](../README.zh-Hant.md) · [All seven labs](../README.en.md)
