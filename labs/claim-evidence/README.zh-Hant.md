# 四條引用夠不夠？把一句話拆成兩項來算

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

打開 [8 筆虛構事件](events.csv)，先遮住下表。前四筆涉及檢驗報告，後四筆記錄同一份文件的版本變化。時刻皆為同一天、同一時區。本練習只核對記錄之間的關聯。

## 試驗一　有更正紀錄就能寫「已確認」嗎？

摘要寫著「R17 在 14:20 更正，接收方已確認更正版」。第一項須同時核對更正動作和時間。第二項須找到接收方對這一版的明確確認。結論有兩項，所以分母是 2，與引用筆數無關。

| 引用 | 紀錄 | 14:20 更正 | 接收方確認 R17 V2 |
| --- | --- | --- | --- |
| A | R17 初稿 V1 | 無依據 | 無依據 |
| B | R17 V2 的更正事件 | 支持 | 無依據 |
| C | R18 V2 的確認事件 | 無依據 | 另一份報告 |
| D | R17 V2 的傳送紀錄 | 無依據 | 僅傳送 |

只有 B 支持第一項，得 1/2。把 C 換成 R17 V1 的確認，仍是 1/2。再把 C 換成接收方於 14:27 明確確認 R17 V2，才是 2/2。缺少依據時，第二項可改成「目前的紀錄不足以證明接收方已確認更正版」。重複引用 B 不會多得一分。

## 試驗二　最新版本一定對應簽署事件嗎？

簽署事件 S1 指向文件 NOTE 的 V2，09:12 又儲存了 V3。按最後儲存時間會選到 V3。沿 S1 的文件和版本編號查找，結果仍是 V2。拿掉 N2 再試，應回報「無法定位」，不能改選最新版本。

這組模擬紀錄只用於定位版本。它無法判定簽名是否真實、是否具有法律效力，或哪種歸檔流程適用於某家醫院。

## 本機驗證

將 [事件表](events.csv)、[核對程式](evidence.py) 與 [九項測試](test_evidence.py) 存在同一目錄。進入該目錄後，以 Python 3.8 以上版本執行。無需連網。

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

斜線左右分別列出兩項結論的支持紀錄。短橫線表示未找到依據。程式以 `recipient_confirmed` 代表接收方明確確認，時間須在 14:20 或之後。一般技術回覆另記為 `transport_receipt`。

[原文 · 更正與確認](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/ai-grounding#replay) · [原文 · 初稿與簽署稿](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/signed-draft#replay)

[HL7 FHIR R4 的回應識別碼](https://hl7.org/fhir/R4/messageheader-definitions.html#MessageHeader.response.identifier)用於追溯原訊息，[來源紀錄的目標參照](https://hl7.org/fhir/R4/provenance-definitions.html#Provenance.target)可以指向特定版本。CSV 和評分規則均為教學設計。
