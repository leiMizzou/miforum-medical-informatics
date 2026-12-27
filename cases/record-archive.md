# 03/07 · 病案归档 · Archiving

[蜜蜂会 MiForum](../README.md) · [繁體中文](../README.zh-Hant.md) · [English](../README.en.md)

## 签署清单和归档清单都是两份，为什么还缺一份？

[电子病历与病案如何区分？归档时核对什么？](https://beta.miforum.net.cn/medical-informatics/knowledge/record-archive)

簽署清單和歸檔清單都是兩份，為什麼還缺一份？

[電子病歷與病案如何區分？歸檔時核對什麼？](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/record-archive)

Both lists have two documents. Which signed version is missing?

[When does an electronic record become an archived case file?](https://beta.miforum.net.cn/en/medical-informatics/knowledge/record-archive)

## 动手验证 · 實作 · Try it

数据均为虚构。下载仓库后，在 [knowledge_lab.py](../knowledge_lab.py) 所在目录用 Python 3.8+ 运行下方代码。

資料均為虛構。下載儲存庫後，請在程式所在目錄執行下方程式碼。

All inputs are synthetic. Run the following code from the repository root with Python 3.8 or later. No external packages are required.

```python
from knowledge_lab import archive_gap

signed = [("A", 1), ("C", 2)]
manifest = [("A", 1), ("C", 1)]
print(archive_gap(signed, manifest))
print(archive_gap(signed, manifest + [("C", 2)]))
```

## 运行结果 · 執行結果 · Expected output

```text
[('C', 2)]
[]
```

第一次归档只有 C 的第一版。补入第二版后，签署清单的每个版本都能找到。这个方向的核对仍允许保留旧版。

第一次歸檔只有 C 的第一版。補入第二版後，簽署清單的每個版本都能找到。這個方向的核對仍允許保留舊版。

The first manifest contains only revision 1 of C. Adding revision 2 covers every signed version. This one-way check still permits older versions.

## 进阶 · 進階 · Further practice

[增加 B1 后，比较六份清单](../labs/archive-manifest/README.md) · [加入 B1 後，比較六份清單](../labs/archive-manifest/README.zh-Hant.md) · [Add B1 and compare six manifests](../labs/archive-manifest/README.en.md)

[按签署事件查版本](../labs/claim-evidence/README.md) · [依簽署事件查版本](../labs/claim-evidence/README.zh-Hant.md) · [Follow the signing event](../labs/claim-evidence/README.en.md)

[附件内容与挂接核对](../labs/attachment-match/README.md) · [附件內容與連結核對](../labs/attachment-match/README.zh-Hant.md) · [Match attachments to records](../labs/attachment-match/README.en.md)

[全部练习](../README.md) · [全部練習](../README.zh-Hant.md) · [All seven labs](../README.en.md)
