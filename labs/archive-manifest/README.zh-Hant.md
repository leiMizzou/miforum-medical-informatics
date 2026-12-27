# 三份文件都簽了，歸檔後能開啟幾份？

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

**先找出唯一一組版本全對、可讀版本卻只有兩個的清單。** 假設簽署清單上有 A1、B1 和 C2。字母表示文件，數字表示版本。歸檔時有人多交了一次 A1，有人交了 C1。只看總數，兩種錯誤都會漏掉。

## 用試算表核對

開啟 [18 筆模擬資料](manifest.csv)，依 `scenario` 分組。每組先算筆數，再將 `document` 和 `version` 兩欄一起與簽署清單比對。每個簽署版本最多計一次。最後只保留 `readable` 為 1 的資料，重新比對。同一版本只要有一份能開啟，就算可讀。

| 情境 | 筆數 | 相符 | 可讀 | 如何解讀 |
| --- | ---: | ---: | ---: | --- |
| missing | 2 | 2/3 | 2/3 | 少了 C2 |
| old | 3 | 2/3 | 2/3 | C1 無法代替 C2 |
| duplicate | 3 | 2/3 | 2/3 | A1 重複，仍缺 C2 |
| unreadable | 3 | 3/3 | 2/3 | 清單有 C2，開啟失敗 |
| complete | 3 | 3/3 | 3/3 | 三個簽署版本都能開啟 |
| retained | 4 | 3/3 | 3/3 | 還保留了舊版 C1 |

## 用 Python 驗算

將 [程式](archive_manifest.py)、[資料](manifest.csv) 和 [測試](test_archive_manifest.py) 放在同一目錄。使用 Python 3.8 或更新版本，無須連網或安裝其他套件。

```sh
python3 archive_manifest.py
python3 -m unittest -v test_archive_manifest
```

輸出的 `missing` 表示清單缺少的簽署版本，`unavailable` 表示已相符卻無法開啟的版本。也可以把網頁下載的單組 CSV 路徑加在程式名稱後面。試著在 unreadable 補一筆 `unreadable,C,2,1`。結果是 4 筆資料、3 個相符、3 個可讀。

本練習只用虛構資料，可讀狀態由樣本提供。練習沒有讀取真實病歷，也不判斷檔案內容、簽章效力或歸檔是否合規。

[蜜蜂會醫學資訊學知識庫 · 病歷與病案](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/record-archive#evidence)
