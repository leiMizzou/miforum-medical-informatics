# 兩個模型答案相同，怎麼找到它們一起答錯的地方？

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

兩套模型對 20 份模擬報告中的 17 份給出相同答案。如果只檢查另外 3 份，就會漏掉 2 份共同錯誤。加入一份兩者答案一致、原始報告缺失的樣本後，一致率變為 18/21。可對照原文的仍是 17 份，其中 15 份相符。

## 動手試一遍

請在這個目錄執行下方三個指令。第一個只做模型複核，第二個跑完全部 12 題，第三個檢查 21 個預期結果與邊界情況。[程式](review.py)只需 Python 3.8 或更新版本，與 `data` 放在一起即可離線執行。[測試檔](test_review.py)列出了會改變結果的條件。

```sh
python3 review.py model-review
python3 review.py
python3 -m unittest -v test_review
```

每一題都有自己的模擬輸入。先複製一份目錄再修改，保留原件做基準測試。終端機按表格順序輸出數值，部分表格第一欄另加了中文列名。短橫線表示沒有可計算的分母、關聯或數值。零代表查到的紀錄數為零。所有案例僅示範資訊系統中的資料關係。

## 缺原文的一致結果怎麼算？

`python3 review.py model-review`

[模擬輸入](data/model-review.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/model-review#replay)

| 兩模型一致 | 查核後相符 | 共同錯誤 | 一致但缺原文 |
| --- | --- | --- | --- |
| 17/20 | 15/17 | 2 | 0 |
| 18/21 | 15/17 | 2 | 1 |

將 `extra_unverified_agreements` 從 1 改為 3。兩套模型在 20/23 份的結論相同。仍有 2 份確認出錯、3 份無法核實。

## 交班時誰接手了 R8？

`python3 review.py alert-ownership`

[模擬輸入](data/alert-ownership.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/alert-ownership#replay)

| R8 截至 | 甲班檢視 | 乙班接手 | 完成紀錄 |
| --- | --- | --- | --- |
| 17:03 | 1 | 0 | 0 |
| 17:04 | 2 | 0 | 0 |
| 17:05 | 2 | 1 | 0 |

將最後一筆紀錄的 `accepted` 改成 `opened`。即使乙班也開啟報告，17:05 的接手數仍為 0。查不到完成紀錄時，實際處理情況未知。

## 歸檔後的補記指向哪份文件？

`python3 review.py archive-addendum`

[模擬輸入](data/archive-addendum.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/archive-addendum#replay)

| 核對時點 | 文件數 | 補記數 | 連到原文 |
| --- | --- | --- | --- |
| 6 日 18:00 | 1 | 0 | — |
| 7 日 09:00 | 2 | 1 | 1/1 |
| 移除指向後 | 2 | 1 | 0/1 |

將 A1 的 `parent` 改成不存在的 D8。7 日能讀到兩份文件，補記卻無法連到 D9。6 日的快照仍只有一份。

## 兩筆登記都有號碼，為什麼仍可能配錯？

`python3 review.py newborn-identifiers`

[模擬輸入](data/newborn-identifiers.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/newborn-identifiers#replay)

| 配對方式 | T1（E1） | T2（E2） | 就醫紀錄相符 |
| --- | --- | --- | --- |
| 依回傳順序 | F2 | F1 | 0/2 |
| 依就醫編號 | F1 | F2 | 2/2 |

交換 `returned` 兩筆資料的順序。依回傳順序配對的結果會變，按 E1、E2 配對的結果仍為 2/2。只有家庭聯絡資料的通知不會自動配號。

## 哪一筆退回通知要人工查核？

`python3 review.py order-replacement`

[模擬輸入](data/order-replacement.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/order-replacement#replay)

| 退回通知 | 09:06 受理 | 09:07 退回 | 通知配對 |
| --- | --- | --- | --- |
| 有申請編號 | B11 | A10 | 2/2 |
| 無申請編號 | B11 | — | 1/2 |

將 `drop_id_at` 改成 `09:06`。無法歸屬的變成第一筆通知，仍然只有 1/2 能配對。原來的模擬中 B11 已受理。

## 收到兩筆回覆，三個下游工作取消了幾個？

`python3 review.py cancel-in-flight`

[模擬輸入](data/cancel-in-flight.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/cancel-in-flight#replay)

| 已確認的工作 | 回覆數 | 取消涵蓋率 | 仍待核對 |
| --- | --- | --- | --- |
| C7 + C7 | 2 | 1/3 | T7 + B7 |
| C7 + T7 | 2 | 2/3 | B7 |

將第二批的 T7 換成 B7。涵蓋率仍為 2/3，待核項目變成 T7。若兩筆都改成 C7，去重後僅確認 1 項。

## 兩筆 16:00 待辦一定是重複產生的嗎？

`python3 review.py standing-order`

[模擬輸入](data/standing-order.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/standing-order#replay)

| 排程 | 原定時點數 | 待辦筆數 | 重複筆數 |
| --- | --- | --- | --- |
| 重跑前 | 3 | 1 | 0 |
| 重複產生後 | 3 | 2 | 1 |

將 `extra` 裡的申請編號 P1 改成 P2。兩筆待辦分屬不同申請，重複數回到 0。這裡僅檢查相同申請在同一預定時點有幾筆待辦。

## 相同的 007，在兩個院區各代表什麼？

`python3 review.py local-code-collision`

[模擬輸入](data/local-code-collision.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/local-code-collision#replay)

| 可定位 | 項目甲 | 項目乙 | 待核 |
| --- | --- | --- | --- |
| 10/10 | 4 | 6 | 0 |
| 10/11 | 4 | 6 | 1 |

交換 `dictionary` 中兩列的順序，甲 4 筆、乙 6 筆維持不變。將 `extra` 的空白來源改為 `West`，乙變為 7 筆。

## 2 與 2000 在什麼條件下可以比較？

`python3 review.py unit-equivalence`

[模擬輸入](data/unit-equivalence.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/unit-equivalence#replay)

| 第 2 列單位 | 第 1 列（mg/L） | 第 2 列（mg/L） | 可納入比較 |
| --- | --- | --- | --- |
| 保留 | 2000 | 2000 | 2/3 |
| 清空 | 2000 | — | 1/3 |

將第 3 列的空白方法改為 M。即使第 2 列遺失單位，仍有 2/3 能依相同方法和可換算的單位比較。程式僅處理本題的兩種質量濃度單位。

## 回覆慢兩秒，時鐘偏差的範圍會變多大？

`python3 review.py partner-handoff`

[模擬輸入](data/partner-handoff.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/partner-handoff#replay)

| A 往返（秒） | B 快至少（秒） | B 快至多（秒） | B 寫入耗時（秒） |
| --- | --- | --- | --- |
| 4 | 118 | 122 | 30 |
| 6 | 116 | 122 | 30 |

第一列假設回覆在 4 秒傳回，第二列改為 6 秒。將 `write_b_s` 從 152 改為 162。接收端寫入耗時變成 40 秒，偏差區間不變。兩端時鐘各自穩定，往返訊息按 T8 配對。

## 連線時全能開啟，離線時會少幾份？

`python3 review.py export-readability`

[模擬輸入](data/export-readability.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/export-readability#replay)

| 只有外部連結 | 離線可讀 | 連線可讀 | 離線可讀率 |
| --- | --- | --- | --- |
| 3 | 17/20 | 20/20 | 85% |
| 4 | 16/20 | 20/20 | 80% |

從 `external_only` 移除 D20，保留應交清單。兩列連線可讀都降為 19/20，離線結果不變。這裡用有無內嵌正文模擬離線可讀性，實際驗收仍應逐份開啟。

## 第五份公告能證明系統上線嗎？

`python3 review.py award-evidence`

[模擬輸入](data/award-evidence.json) · [查看原題與依據](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/award-evidence#replay)

| 文件數 | 有合約 | 有清點紀錄 | 有運作日期 |
| --- | --- | --- | --- |
| 4 | 1/2 | 0/2 | 0/2 |
| 5 | 1/2 | 1/2 | 0/2 |

將 `extra` 的 `inventory` 改為 `contract`，仍指向第一標包。合約公告增加，合約涵蓋率仍為 1/2。兩包都查不到運作日期，實際上線數量未知。
