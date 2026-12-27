# 醫院檢驗報告更正後，舊回覆能證明新版已送達嗎？

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

不能。更正報告發出後，舊回覆仍只對應初版。依訊息編號核對，兩筆回覆可能只涵蓋兩則訊息中的一則。即使兩則訊息都收到回覆，接收系統也可能拒收更正版。

09:00 為初版 R1 送出 M1，09:10 為更正版 R2 送出 M2。傳送紀錄有兩筆，編號不同。以下三組回覆各自獨立，請勿把六筆資料合併計算。

固定 09:02 的回覆為 M1 ok，只改 09:12 的回覆。先把訊息編號從 M1 改成 M2，回覆涵蓋率從 1/2 升到 2/2。再把 M2 的狀態改成 fatal-error，系統成功處理的訊息就從兩則降到一則。三種情況都沒有 R2 的閱讀紀錄。

開啟 [responses.csv](responses.csv)，依 scenario 分組。每組先數 identifier 有幾個不同值，再只看 code 為 ok 的列重算一次。兩項都除以 2。最後一欄填「未知」，因為沒有提供閱讀事件。

| 組 | 09:12 的回覆 | 有回覆 | 處理成功 | R2 已讀 |
| --- | --- | --- | --- | --- |
| A | M1 ok | 1/2 | 1/2 | 未知 |
| B | M2 ok | 2/2 | 2/2 | 未知 |
| C | M2 fatal-error | 2/2 | 1/2 | 未知 |

用 Python 3.8 或更新版本在此目錄執行 [程式](receipts.py) 與 [測試](test_receipts.py)。不需安裝第三方套件。

```bash
python3 receipts.py
python3 -m unittest test_receipts
```

把 C 組第二筆的 fatal-error 改為 transient-error，再執行程式。數量相同，這次表示暫時出錯。還原 CSV 後執行六項測試。

本例只取 FHIR R4 的兩個欄位。用 MessageHeader.response.identifier 比對原訊息的 MessageHeader.id，再查 response.code。ok 表示系統已接受訊息並處理成功，fatal-error 表示因訊息內容有問題而拒收。表中兩項比例都以送出的兩則不同訊息為分母，依訊息編號去重。是否有人讀過報告，須另查閱讀紀錄。

所有紀錄均為虛構。CSV 只摘錄回覆的關鍵欄位，不是可直接交換的 FHIR 訊息。統計方法僅適用於本練習。

[MessageHeader.response.identifier](https://hl7.org/fhir/R4/messageheader-definitions.html#MessageHeader.response.identifier) · [Response codes](https://hl7.org/fhir/R4/codesystem-response-code.html)

[官網原題與對照表](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/report-delivery#replay)
