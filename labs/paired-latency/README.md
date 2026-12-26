# 100 次点击，两道时限 · 100 clicks, two deadlines

[简体中文](#hans) · [繁體中文](#hant) · [English](#english)

<a id="hans"></a>

## 简体中文

假设医院验收一个起草工具。一次点击之后，**2 秒内出现首个正文字符、12 秒内拿到完整草稿**，两项都做到才算通过。100 次里至少 95 次通过才达标。这里的时限是练习假设，所有记录都是模拟数据。

第 1 至 5 次首字超时，第 3 至 7 次全文超时。把两列分开算，分别都有 95 次按时。但第 3、4、5 次出现在两组里，失败的只有 7 个不同编号，因此同时达标的是 **93 次**。

先用表格打开 [example.csv](example.csv)。在同一行同时筛选第二列不超过 2,000、第三列不超过 12,000，数一数剩几行。再把下方命令的 `--overlap` 从 3 改成 0 或 5，先猜结果再运行。可用[原文中的同次点击示例](https://beta.miforum.net.cn/articles/post_3ef70002ce5d4942ba3de61f08f61f4f#section-11)核对。

<a id="hant"></a>

## 繁體中文

假設醫院驗收一套草稿工具。一次點選後，**2 秒內出現首個正文字元、12 秒內取得完整草稿**，兩項都做到才算通過。100 次裡至少 95 次通過才達標。時限是練習假設，所有記錄都是模擬資料。

第 1 至 5 次首字逾時，第 3 至 7 次全文逾時。兩項分開算，各有 95 次準時。第 3、4、5 次重複出現，只有 7 個不同編號失敗，所以同時達標的是 **93 次**。

用試算表開啟 [example.csv](example.csv)，在同一列同時篩選第二欄不超過 2,000、第三欄不超過 12,000。數完剩下的列數，再把下方指令的 `--overlap` 從 3 改成 0 或 5。可用[原文的點選範例](https://beta.miforum.net.cn/zh-hant/articles/post_3ef70002ce5d4942ba3de61f08f61f4f#section-11)核對。

<a id="english"></a>

## English

A hospital tests a drafting tool. For a click to pass, **the first character must appear within 2 seconds and the complete draft within 12 seconds**. The target is 95 passes out of 100. These are hypothetical limits for a simulation.

Clicks 1–5 miss the first deadline. Clicks 3–7 miss the second. Each deadline is met 95 times, but clicks 3, 4 and 5 occur in both sets of late clicks. Seven distinct clicks failed, so only **93** met both deadlines.

Open [example.csv](example.csv) in a spreadsheet and filter for rows where column B is at most 2,000 **and** column C is at most 12,000. Count the remaining rows. Predict what happens when you change `--overlap` from 3 to 0 or 5. [Read the worked example in the original article](https://beta.miforum.net.cn/en/articles/post_3ef70002ce5d4942ba3de61f08f61f4f#section-11).

## 离线复算 · 離線驗算 · Run offline

Python 3.8+ · 标准库 · 標準函式庫 · Standard library only

```sh
python3 paired_latency.py --csv example.csv
python3 paired_latency.py --overlap 0
python3 paired_latency.py --overlap 3
python3 paired_latency.py --overlap 5
python3 paired_latency.py --overlap 3 --export
python3 -m unittest -v test_paired_latency
```

| 两项都慢的次数 / 兩項皆逾時 / Late on both | 未达标 / 未達標 / Distinct failures | 同时达标 / 同時達標 / On time for both |
| ---: | ---: | ---: |
| 0 | 10 | 90% |
| 3 | 7 | 93% |
| 5 | 5 | 95% |

`on_time_for_both = 100 − (5 + 5 − late_on_both)`

- [paired_latency.py](paired_latency.py) 和 [测试](test_paired_latency.py) 均可离线运行。CSV 只有模拟编号与两列毫秒数。检查器拒绝漏号和重复编号。真实测试还要计入错误、中断和重试，这个小例子只讨论两项耗时。
- 下載同一目錄的程式與測試檔即可離線執行。CSV 只含模擬編號和兩欄毫秒數，檢查程式會拒絕漏號或重複編號。實際測試還要計入錯誤、中斷和重試。
- Download the files in this folder and run the commands there. Times are in milliseconds. Each simulated ID from 1 to 100 must occur exactly once. This example assumes every click returns a complete draft. A real evaluation must also account for errors, interrupted responses and retries.
