# 就醫助手說預約成功，哪一筆紀錄可以作準？

[简体中文](README.md) · [English](README.en.md) · [原文](https://beta.miforum.net.cn/zh-hant/articles/post_dbad65cdaddc40c183dc7970662562c6)

畫面同樣顯示「請求逾時」，有的預約已經成立，有的仍查不到結果。該怎麼驗收會發送提醒的 AI 就醫助手？

先開啟 [14 列模擬紀錄](snapshots.csv)，暫時遮住下方答案。C 和 D 都遇到逾時，E 取消掛號後又收到舊提醒。三位使用者現在各能確認什麼？

## 先判斷，再驗算

一組 `case` 代表一次預約嘗試。`signal` 是畫面上的線索，`requested_site` 是選擇的院區。後四欄是從預約系統讀回的預約編號、院區、版次與狀態。四欄全空表示沒有讀回紀錄。

1. 依預約嘗試分組，移除完全相同的回報。看到剩餘名額只能說當時還有時段。逾時後沒有查到紀錄，結果仍然不明。
2. 同一次嘗試出現多個預約編號，交由人工核對。只在同一編號內比較版次。最新版的紀錄彼此矛盾時，也要人工核對。
3. 核對最新紀錄的院區。與申請不符時仍須人工核對。院區相符後，再用 `pending`、`booked`、`cancelled` 區分等待確認、預約成功與已取消。

|嘗試|證據|本題答案|
|---|---|---|
|A|只看到可掛號的時段|僅見剩餘名額|
|B|有申請編號，系統仍在等確認|等待確認|
|C|請求逾時，沒有讀回紀錄|結果不明|
|D|請求逾時，南院第 2 版確認|已確認|
|E|北院第 2 版取消，第 1 版的確認訊息較晚送達|已取消|
|F|申請北院，卻讀到南院的確認|人工核對|
|G|同一編號、同一版次的確認重複送達|已確認一次|
|H|同一編號的第 2 版同時出現確認與取消|人工核對|
|I|一次請求查到兩個預約編號|人工核對|

按嘗試次數計算，只有 D 和 G 能確認，共 2/9。另有 3/9 需要人工核對。按列數計算，會將 G 算兩次，也會把 E 過期的確認算進去。這些比例只用於核對範例。

## 反轉順序再算一次

下載本目錄，在目錄中使用 Python 3.8 或更新版本執行[核對程式](appointment_check.py)與[測試](test_appointment_check.py)。只需要標準函式庫。

```sh
python3 appointment_check.py
python3 appointment_check.py --case E --reverse
python3 -m unittest -q
```

第二行應顯示 `E  cancelled`。將 F 回傳的院區從 `south` 改為 `north`，預期確認數從 2 變成 3。還原範例後再執行測試。

## 說明與延伸

資料全屬虛構。程式只讀取隨附檔案，不會連線到醫院或發出預約。請勿放入真實病人資料。

三個狀態詞參照 [HL7 FHIR R4 預約狀態表](https://hl7.org/fhir/R4/codesystem-appointmentstatus.html)。本題的數字版次、分組方式和人工核對規則是練習約定。CSV 僅供教學，實際系統的版本識別碼不能一律當成數字排序。

繼續閱讀[醫療智慧體如何核對預約](https://beta.miforum.net.cn/zh-hant/topics/medical-agents)、[醫院資訊系統整合練習](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/his-integration)或[醫學人工智慧的應用與評估](https://beta.miforum.net.cn/zh-hant/medical-ai)。
