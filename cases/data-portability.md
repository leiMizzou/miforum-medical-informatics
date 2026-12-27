# 06/07 · 数据迁移 · Data migration

[蜜蜂会 MiForum](../README.md) · [繁體中文](../README.zh-Hant.md) · [English](../README.en.md)

## 调换行序和调换附件，怎样分辨？

[HIS 换厂商时，如何验证数据能迁走？](https://beta.miforum.net.cn/medical-informatics/knowledge/data-portability)

調換列的順序和調換附件，怎樣分辨？

[HIS 換廠商時，如何驗證資料能遷走？](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/data-portability)

Did two rows change order or did two attachments change owners?

[How to test data portability before changing HIS vendors](https://beta.miforum.net.cn/en/medical-informatics/knowledge/data-portability)

## 动手验证 · 實作 · Try it

数据均为虚构。下载仓库后，在 [knowledge_lab.py](../knowledge_lab.py) 所在目录用 Python 3.8+ 运行下方代码。

資料均為虛構。下載儲存庫後，請在程式所在目錄執行下方程式碼。

All inputs are synthetic. Run the following code from the repository root with Python 3.8 or later. No external packages are required.

```python
from knowledge_lab import attachment_changes

old = [(("R", 1), b"first"), (("R", 2), b"corrected")]
swapped = [(("R", 1), b"corrected"), (("R", 2), b"first")]
print(attachment_changes(old, list(reversed(old))))
print(attachment_changes(old, swapped))
```

## 运行结果 · 執行結果 · Expected output

```text
[]
[('R', 1), ('R', 2)]
```

按报告编号和版本比对文件摘要。第一组只调整清单顺序，第二组两个版本都指向了错误的内容。

按報告編號和版本比對檔案摘要。第一組只調整清單順序，第二組兩個版本都指向了錯誤的內容。

Compare file hashes by report and revision. Reordering rows changes no associations. Swapping file contents breaks both associations.

## 切换回退核对 · 切換回復核對 · Cutover reconciliation

[净增 6 条为什么要核对 13 项？](../labs/rollback-reconcile/README.md) · [淨增 6 筆為何要核對 13 項？](../labs/rollback-reconcile/README.zh-Hant.md) · [How can six more records hide a failed edit?](../labs/rollback-reconcile/README.en.md)

[全部练习](../README.md) · [全部練習](../README.zh-Hant.md) · [All seven labs](../README.en.md)
