# 02/07 · 医嘱分工 · Order roles

[蜜蜂会 MiForum](../README.md) · [繁體中文](../README.zh-Hant.md) · [English](../README.en.md)

## 任务从 A 转给 B，实际执行者是谁？

[医嘱录入人、申请人和执行人怎样区分？](https://beta.miforum.net.cn/medical-informatics/knowledge/clinical-orders)

任務從 A 轉給 B，實際執行者是誰？

[醫囑輸入人、申請人和執行人怎樣區分？](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/clinical-orders)

A task moves from A to B. Who completed it?

[Who entered, authorized and performed a clinical order?](https://beta.miforum.net.cn/en/medical-informatics/knowledge/clinical-orders)

## 动手验证 · 實作 · Try it

数据均为虚构。下载仓库后，在 [knowledge_lab.py](../knowledge_lab.py) 所在目录用 Python 3.8+ 运行下方代码。

資料均為虛構。下載儲存庫後，請在程式所在目錄執行下方程式碼。

All inputs are synthetic. Run the following code from the repository root with Python 3.8 or later. No external packages are required.

```python
from knowledge_lab import orders

events = [("entry", "E"), ("request", "R"), ("assign", "A"), ("assign", "B")]
print(orders(events))
print(orders(events + [("complete", "C")]))
```

## 运行结果 · 執行結果 · Expected output

```text
('E', 'R', 'B', '?')
('E', 'R', 'B', 'C')
```

第四列的问号表示缺少执行记录。加入 C 的完成事件后，第三列仍是 B，保留了最后一次分派。

第四欄的問號代表缺少執行紀錄。加入 C 的完成事件後，第三欄仍是 B，保留了最後一次分派。

The question mark means completion is unknown. Recording C as the performer leaves B in the assignment field.

[全部练习](../README.md) · [全部練習](../README.zh-Hant.md) · [All seven labs](../README.en.md)
