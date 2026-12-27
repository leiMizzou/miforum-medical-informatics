# 同一個編號還能沿用嗎？六道醫院資訊系統驗收題

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

先看開單日。甲院 420 號在 3 月 1 日之前歸 A，3 月 2 日起歸 B。2 月 27 日開的申請在 3 月 3 日回傳，仍可追到 A。若只查今天的號碼對照表，就會把結果給 B。

以下是六組虛構的驗收資料。每題只改一個條件，先預測變化，再核對數字。表中「—」表示沒有對應編號或暫時無法比較。紀錄、費用和判斷條件僅供練習。實際專案要核對當地約定和原始憑據。

在這個目錄執行以下三個指令。只需 Python 3.8 或以上版本。第一個重算第一題，第二個依序輸出六題的數值欄，第三個執行 23 項檢查。[計算程式](changes.py)從本機讀取 JSON，[測試](test_changes.py)還會刻意改動日期、版本和費用。請保留原件，另存副本再修改。

~~~sh
python3 changes.py identity-reuse
python3 changes.py
python3 -m unittest -v test_changes
~~~

## 1. 改成 3 月 1 日開單會怎樣？

H1 和 H2 都使用 420。先依機構與編號篩選，再用開單日查發號區間。包含起始日，不含結束日。這份模擬資料給 H1 留出 3 月 1 日的空檔。沒有日期、區間重疊或原申請與配對結果衝突，都留待查證。

| 模擬開單日 | 有效區間數 | 歸檔至 | 待核數 |
| --- | ---: | ---: | ---: |
| 2026-02-27 | 1 | A | 0 |
| 2026-03-01 | 0 | — | 1 |
| 無日期 | 0 | — | 1 |

[模擬輸入](data/identity-reuse.json) · [官網原題與驗算](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/identity-reuse#replay)

## 2. 拆回兩份檔案，為什麼 6 筆仍可能少 1 次就醫？

原始清單有 A1、A2、B1、B2、B3，合併後又有 C1。第二列的 6 筆紀錄裡 A2 重複，C1 缺失。把 C1 放入待核清單後，6 個編號才各出現一次。把 A2 整筆移給 B，計數仍然過關。歸屬要另查原始憑據。

| 拆分清單 | 筆數 / 相異數 | 重複編號 | 缺少編號 |
| --- | ---: | ---: | ---: |
| 少一筆 | 5 / 5 | — | C1 |
| 錯放 A2 | 6 / 5 | A2 | C1 |
| 重複寫入 C1 | 7 / 6 | C1 | — |
| C1 待核 | 6 / 6 | — | — |

[模擬輸入](data/identity-unmerge.json) · [官網原題與驗算](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/identity-unmerge#replay)

## 3. 舊碼 P 拆成 P1 和 P2，為什麼總數多了 1？

舊目錄的 8 筆 P 中，3 筆可歸 P1，4 筆可歸 P2，r8 待核。另有 5 筆 Q 不變。補齊 r8 的依據後，應把它從待核清單移入 P2。重複對應與忘記移出待核清單都會產生 14 筆，要對照 r8 才能區分。

| r8 的去向 | P1 + P2 + Q | 待核 | 總數 |
| --- | ---: | ---: | ---: |
| 待核 | 3 + 4 + 5 | 1 | 13 |
| 轉入 P2 | 3 + 5 + 5 | 0 | 13 |
| P1 和 P2 | 4 + 5 + 5 | 0 | 14 |
| P2 和待核 | 3 + 5 + 5 | 1 | 14 |

[模擬輸入](data/terminology-retirement.json) · [官網原題與驗算](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/terminology-retirement#replay)

## 4. 結果 R6 收到兩次，應該保存幾個版本？

本例中 O71 在切換後對應 N18。每則訊息依序記錄舊申請編號、結果編號、版本和被更正的版本。同一版本重送只記一份結果。第 2 版指向第 1 版時，兩版都要保留。移除 O71 的對應關係後，兩次接收都留待查證。

| R6 的情形 | 接收次數 | 歸檔版本數 | 待核訊息 |
| --- | ---: | ---: | ---: |
| 同版重送 | 2 | 1 | 0 |
| 更正為第 2 版 | 2 | 2 | 0 |
| 無對照 | 2 | 0 | 2 |

[模擬輸入](data/cutover-order.json) · [官網原題與驗算](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/cutover-order#replay)

## 5. 閘道確認 1000 次，撤銷生效了嗎？

996 次查詢，加上新增、修改、撤銷、重送各一次，共 1000 次請求。每次撤銷後都用同一申請編號回查。第二輪閘道已確認，接收端仍為 active。第三輪重送後才改為 revoked。這次恢復另計，首次撤銷仍是 0/1。

| 模擬輪次 | 閘道確認 | 首次撤銷生效 | 重送恢復數 |
| --- | ---: | ---: | ---: |
| 缺回覆 | 999/1000 | 0/1 | 0 |
| 有回覆 | 1000/1000 | 0/1 | 0 |
| 重送後恢復 | 1000/1000 | 0/1 | 1 |

[模擬輸入](data/interface-sampling.json) · [官網原題與驗算](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/interface-sampling#replay)

## 6. 雲端病歷匯出演練費加到多少，兩家才一樣？

本題以萬元人民幣為單位。以三整年和期末匯出一次計算，不折現。甲的基本總價為 6 + 3 × 8 + 4，乙為 3 + 3 × 9 + 1。兩家範圍相同且乙的演練費多 3 萬元時，總價相同。若影像是否包含在交付內容裡還沒確定，最後一列先不比較。

| 演練費 甲 / 乙 | 甲合計 | 乙合計 | 乙減甲 |
| --- | ---: | ---: | ---: |
| 0 / 0 | 34 | 31 | -3 |
| 0 / 3 | 34 | 34 | 0 |
| 0 / 5 | 34 | 36 | 2 |
| 範圍待核 | — | — | — |

[模擬輸入](data/subscription-cost.json) · [官網原題與驗算](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/subscription-cost#replay)
