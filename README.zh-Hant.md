# 蜜蜂會 MiForum · 醫學資訊學實作練習

[English](README.en.md) · [简体中文](README.md) · [醫學資訊學入門](https://beta.miforum.net.cn/zh-hant/medical-informatics)

## 七個醫院資訊系統小實驗

從[蜜蜂會醫學資訊學知識庫](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge)選了七個問題。先預測結果，再用 [knowledge_lab.py](knowledge_lab.py) 核對。資料都是虛構的，只需 Python 3.8 或更新版本，無需連網或安裝額外套件。下載程式後在同一目錄執行。

```sh
python3 knowledge_lab.py
python3 knowledge_lab.py report-delivery
python3 -m unittest -v knowledge_lab
```

| 問題與原文 | 先想一想 | 執行後核對 | 對照練習 |
|---|---|---|---|
| [病人主索引](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/patient-identity) | 兩院都發了 0007，甲院又傳一次。 | 按發號系統與號碼分組，得到兩個鍵，次數為 2 和 1。 | [01 · 執行與解讀](cases/patient-identity.md) |
| [醫囑分工](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/clinical-orders) | 改派後還沒執行，執行人欄位應顯示誰？ | 顯示問號。補上完成事件，才看到執行團隊。 | [02 · 執行與解讀](cases/clinical-orders.md) |
| [病歷歸檔](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/record-archive) | 簽署和歸檔各三份，為何還缺文件？ | 清單只有 C 的第一版，找不到已簽署的第二版。 | [03 · 執行與解讀](cases/record-archive.md) |
| [臨床術語](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/clinical-terminology) | 同一縮寫出現在檢查目錄和報告標題中。 | 兩個本地項目名稱歸到 test-7，單獨的縮寫留待複核。 | [04 · 執行與解讀](cases/clinical-terminology.md) |
| [HIS 整合](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/his-integration) | 申請 A17 連發兩遍，再撤銷一次。 | 待辦數依序為 1、1、0。 | [05 · 執行與解讀](cases/his-integration.md) |
| [資料移轉](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/data-portability) | 附件數量沒變，舊報告卻開啟了更正版。 | 按報告和版本比對附件，定位到 R 的第一版。 | [06 · 執行與解讀](cases/data-portability.md) |
| [報告送達](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/report-delivery) | 初版的回執來了兩次，更正版發出了。 | 初版有接收證據，更正版只有傳送紀錄，兩版的閱讀狀態都未知。 | [07 · 執行與解讀](cases/report-delivery.md) |

試著修改 `report_delivery()`。在 `rows = delivery(messages, events)` 前加一行 `events.append(("m2", "received"))`，再執行第二個指令。更正版現在有接收紀錄，閱讀狀態為什麼仍是 `unknown`？把新增那行的 `m2` 改成 `m1`，觀察哪一版受影響。第三個指令執行七項獨立測試。

這些規則只用於示範資料關係。`test-7` 是虛構的本地編號，訊息事件也不代表臨床處理結果。

## 同一個編號還能沿用嗎？六道醫院資訊系統驗收題

一份 2 月開出的申請，3 月才回來。號碼已經換人，報告該進哪份檔案？試著改動開單日，再看[六道驗收題的模擬輸入和對照表](labs/change-checks/README.zh-Hant.md)。

為什麼收到兩筆回覆，更正報告仍可能被拒收？對照[醫院檢驗報告的三種回覆](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/report-delivery#replay)與[可離線執行的驗算範例](labs/report-receipts/README.zh-Hant.md)。

## 兩個模型都同意，錯在哪裡？

只複核分歧會漏掉兩個共同錯誤。試試[12 個可調整輸入的小實驗](labs/evidence-checks/README.zh-Hant.md)，從模型複核、回覆去重到匯出檔案的離線可讀性。每個實驗都有模擬資料、對照表與驗證方法。

## 切換失敗回復舊系統，淨增 6 筆能證明 13 個事件都復原了嗎？

新增 8 筆、修改 3 筆、撤銷 2 筆。總數相符，哪一筆沒有復原？ [下載與重算](labs/rollback-reconcile/README.zh-Hant.md) · [回復舊系統的原題與算式](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/rollback-reconcile#replay)

## AI 就醫助手說「已預約」，如何確認？

兩次請求都逾時，為何只有一次能確認？用[九次模擬預約](labs/appointment-check/README.zh-Hant.md)檢查遲到的提醒、院區衝突和重複回報。先讀表格，再反轉順序，核對結果是否改變。

## 醫療人工智慧驗收練習 · 兩個 95% 能保證同一次達標嗎？

首字與完整草稿各有 95 次準時回傳，可能只有 90 次兩項都準時。用 [100 筆模擬點選](labs/paired-latency/example.csv) 逐筆核對，試著改變兩組逾時的重合次數。[離線練習與 Python 程式](labs/paired-latency/) · [運算資源預算原文中的例子](https://beta.miforum.net.cn/zh-hant/articles/post_3ef70002ce5d4942ba3de61f08f61f4f#section-11)

## 延伸練習 · FHIR R4 檢驗報告引用

檢驗報告列了兩個項目，手上的檔案是否真的附了兩筆結果？這個小練習用一份虛構的報告示範如何追蹤 FHIR R4 的資源參照。電腦上有 Python 3 即可操作，無須連線或提供病歷。

[在 Google Colab 開啟可執行練習](https://colab.research.google.com/drive/12aHc-JxvVC6oBY2pW3yG034z115yK5vX)。可逐格試驗對調順序、遺漏一項與更正結果。

## 讀取報告

`report.json` 裝有一筆 `DiagnosticReport` 與兩筆 `Observation`。先看報告的 `result` 欄位，找出它指向的兩個識別碼。再執行：

```sh
python3 check_report.py report.json
```

第一列會顯示 `Observation/demo-a -> demo value a`，第二列會顯示 `Observation/demo-b -> demo value b`。試著對調兩筆 Observation 在陣列裡的位置。程式依資源類型與 id 配對，列出的結果順序仍跟著報告走。

## 如果少了一筆

將檔案另存為 `missing.json`，刪除 id 為 `demo-b` 的 Observation 物件，保留報告內的參照，再執行 `python3 check_report.py missing.json`。第二列會出現 `MISSING Observation/demo-b`，結束狀態碼為 1。這表示交付的檔案缺了參照目標；僅憑這個訊息還無法知道檢驗是否執行。

輸入為本機的教學用 JSON 陣列，只處理相對路徑的 Observation 參照。若使用絕對網址或 Bundle 的 fullUrl，需要依所採用的交換方式解析；這個練習不涉及臨床判讀。

可以對照 [HL7 FHIR R4 的 DiagnosticReport.result 定義](https://hl7.org/fhir/R4/diagnosticreport-definitions.html#DiagnosticReport.result)、[Observation 資源](https://hl7.org/fhir/R4/observation.html)以及[蜜蜂會繁體導讀的參照核對段落](https://beta.miforum.net.cn/zh-hant/medical-informatics/fhir#resolve-references)。範例檔可從[蜜蜂會官網下載（JSON）](https://beta.miforum.net.cn/assets/medical-informatics/miforum-r4-example.json)。

## 一句話附上四條引用，兩項結論都有依據嗎？

用 [8 筆模擬事件](labs/claim-evidence/README.zh-Hant.md) 核對更正與確認，再沿著簽署事件找到對應的文件版本。

## 報告更正後，摘要引用哪一版？

把 [report_versions.py](report_versions.py) 和 [四筆虛構紀錄](report-version-lab.csv) 存到同一個資料夾。用 Python 3.8 或更新版本執行 `python3 report_versions.py`。先看取得的資料是否過時，再核對引用版本與輸入。版本相同時，仍須回頭讀原文確認內容。

`match → stale-input → check-citation → match`

[遮住答案自己判斷](https://beta.miforum.net.cn/zh-hant/medical-ai#version-check) · [跟著報告檢查七個環節](https://beta.miforum.net.cn/zh-hant/medical-informatics#case-route)

## 醫療 AI 摘要整體通過率 90%，更正報告只有 30%？

用[100 份模擬報告](labs/summary-evaluation/README.zh-Hant.md)核對第 94 份的引用，再驗算分組通過率。使用試算表或 Python，看看移除拒答後，為何 3/10 會變成 3/8。

## 三份文件都簽了，歸檔後能開啟幾份？

對照[六組模擬歸檔清單](labs/archive-manifest/README.zh-Hant.md)，找出舊版本、重複的資料列和無法開啟的檔案。用試算表或 Python 分別計算資料列數、相符版本數和可讀版本數。

再查[30 份附件](labs/attachment-match/README.zh-Hant.md)。對調兩份一樣大的檔案後，如何用兩張表找出連錯的病歷？

## 測試全過了，接班的人還缺什麼？

從一張設備巡檢單開始，試試[三次交接練習](labs/software-factory/README.zh-Hant.md)。把新增與匯出串起來，再判斷下一班該驗證哪一步。

## 從論壇合譯到今天的練習

醫學信息學論壇（MiForum）的網友曾一起翻譯 HL7。朱若華、李明在[《MiForum論壇的十年紀事》](https://beta.miforum.net.cn/about/ten-years#hl7)（簡體中文）記下了這次合作的經過。早期論壇使用 `bbs.miforum.net.cn`。今天，蜜蜂會在[官網](https://beta.miforum.net.cn/zh-hant/)發表這組練習的導讀。[了解 MiForum 與蜜蜂會的關係](https://beta.miforum.net.cn/zh-hant/medical-informatics/miforum-history#forum-today)。
