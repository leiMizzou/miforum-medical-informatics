# 切換失敗回復舊系統，淨增 6 筆能證明 13 個事件都復原了嗎？

[简体中文](README.md) · [English](README.en.md)

切換後試行了 40 分鐘，期間發生 13 個事件。新增 8 筆，修改 3 筆，撤銷 2 筆。回復舊系統時，以仍有效的紀錄計算，淨增 8 − 2 = 6。即使有一筆修改失敗，這個數字也不變，內容卻有誤。

這是離線練習。下載本儲存庫後，從根目錄以 Python 3.8 或更新版本執行下列指令。程式只讀取隨附的虛構資料，無需連網或安裝第三方套件。請勿填入真實資料。

```sh
cd labs/rollback-reconcile
python3 reconcile.py
python3 -m unittest -v
```

```text
net: expected +6, simulated +6
applied: 12/13
unresolved: E10
```

## 如何找出 E10

開啟 [example.csv](example.csv)。每列依序是事件代號、動作、紀錄代號、預期舊版本、目標版本與快照版本。`-` 代表沒有這筆紀錄。每筆紀錄只對應一個事件。

1. 找到 `E10,edit,D10,v1,v2,v0`。預期從 v1 更新為 v2，快照卻是 v0。程式標記版本衝突，模擬時略過這次修改。
2. 另兩筆修改、8 筆新增和 2 筆撤銷皆符合前提，合計成功 12 項。13 項都有處理結果，仍有 1 項尚未復原。
3. 在練習副本將 E10 最後一欄改成 v1，單獨重跑 `python3 reconcile.py`。現在成功 13/13，淨增仍為 6。
4. 還原副本後，只刪除 E10 這一列。看似成功 12/12，淨增依舊是 6。另取原始 13 個事件代號比對，才會發現少了一筆。

[六項測試](test_reconcile.py)使用原始樣本。這個模擬只檢查獨立事件的版本前提，未處理跨紀錄相依性或實際系統復原。

[回復舊系統的原題與算式](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/labs/rollback-reconcile#replay) · [資料移轉核對背景文章](https://beta.miforum.net.cn/zh-hant/articles/post_326e4f2474e141e2a2b4ebadaff333a2) · [附件版本練習](../../cases/data-portability.md)
