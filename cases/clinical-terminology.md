# 04/07 · 临床术语 · Terminology

[蜜蜂会 MiForum](../README.md) · [繁體中文](../README.zh-Hant.md) · [English](../README.en.md)

## 同一个检查名称换到报告标题里，还能自动映射吗？

[临床术语库怎样处理同义词和缩写？](https://beta.miforum.net.cn/medical-informatics/knowledge/clinical-terminology)

同一個檢查名稱換到報告標題裡，還能自動對應嗎？

[臨床術語庫怎樣處理同義詞和縮寫？](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/clinical-terminology)

Does a catalog mapping still apply in a report title?

[How a clinical terminology service handles synonyms](https://beta.miforum.net.cn/en/medical-informatics/knowledge/clinical-terminology)

## 动手验证 · 實作 · Try it

数据均为虚构。下载仓库后，在 [knowledge_lab.py](../knowledge_lab.py) 所在目录用 Python 3.8+ 运行下方代码。

資料均為虛構。下載儲存庫後，請在程式所在目錄執行下方程式碼。

All inputs are synthetic. Run the following code from the repository root with Python 3.8 or later. No external packages are required.

```python
from knowledge_lab import term_candidates

for field in ("catalog", "report title"):
    print(field, term_candidates("ECG examination", field))
print(term_candidates("ECG", "catalog"))
```

## 运行结果 · 執行結果 · Expected output

```text
catalog test-7
report title review
review
```

示例词典只接受目录中的完整别名。来源字段变了、或只剩缩写时，都交给人工复核。test-7 是虚构编号。

範例詞典只接受目錄中的完整別名。來源欄位改變或只剩縮寫時，都交由人工複核。test-7 是虛構編號。

The example dictionary recognizes the full alias only in the catalog. A different field or a bare abbreviation needs review. The code test-7 is synthetic.

[全部练习](../README.md) · [全部練習](../README.zh-Hant.md) · [All seven labs](../README.en.md)
