# 移轉後 30 份附件都能讀，如何找出連錯病歷的兩份？

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

先看接收紀錄最後一欄。每份附件都有內容，位元組數也和原檔相同。**只有 28 份連到了正確的病歷。** 對照[蜜蜂會原題與驗算表](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/missing-attachment#replay)，試著在看答案前找出兩處錯誤。

## 用兩張表定位

[原始清單](manifest.csv)列出 30 組病歷號和附件識別碼。[接收紀錄](observed.csv)列出同一批附件在初次接收、補齊、對調後的內容。每格短文字代表一份完整的虛構檔案。短橫線表示找不到檔案，空白儲存格表示找到了零位元組的檔案。

1. 同時依照 `record` 與 `attachment` 兩欄查找。分母取自原始清單。即使接收紀錄少一列，分母仍是 30。
2. 先檢查檔案有沒有內容，再比較 UTF-8 位元組數，最後逐筆比對實際內容。三個階段都要使用同一份原始清單。
3. 比較 R08 和 R19。若只比較兩批檔案內容的集合，對調前後也看不出差異。

| 病歷號 / 附件識別碼 | 原檔 | 初次接收 | 補齊 | 對調 |
| --- | --- | --- | --- | --- |
| R08 / A08 | DOC-08 | 找不到 | DOC-08 | DOC-19 |
| R19 / A19 | DOC-19 | 零位元組 | DOC-19 | DOC-08 |

兩段文字都是 6 位元組。第一次的 28/30 指有內容的檔案，最後一次的 28/30 指連結正確且內容相符的檔案。初次接收時，逐筆完全相符的也是這 28 份。

## 離線驗算

將兩張表與[核對程式](attachments.py)、[九項測試](test_attachments.py)放在同一資料夾。使用 Python 3.8 或更新版本，無需安裝其他套件。

```sh
python3 attachments.py
python3 -m unittest -q test_attachments
```

```text
stage | nonempty | same size | matched | exceptions
received | 28/30 | 28/30 | 28/30 | R08/A08 missing, R19/A19 empty
repaired | 30/30 | 30/30 | 30/30 | -
swapped | 30/30 | 30/30 | 28/30 | R08/A08 wrong, R19/A19 wrong
```

試著刪除接收表中 R08 這一列。補齊欄會變成 29/30，程式會標示缺少的項目。遇到重複或未知的識別碼組合時，程式會停止並提示檢查輸入。

[HL7 FHIR R4 的 Attachment.size](https://hl7.org/fhir/R4/datatypes-definitions.html#Attachment.size) 描述檔案的位元組數。上述資料、三個階段與評分規則僅供練習。實際核對仍取決於原始清單的可靠性。本例未測試真實文件的顯示、頁數或臨床內容。
