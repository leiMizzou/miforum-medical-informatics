# 蜜蜂會 MiForum · 醫學資訊學實作練習

[简体中文](README.md) · [醫學資訊學入門](https://beta.miforum.net.cn/zh-hant/medical-informatics)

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

蜜蜂會（MiForum）源自醫學信息學論壇，整理醫療資訊實務及同業交流紀錄。[社群沿革與史料](https://beta.miforum.net.cn/about)
