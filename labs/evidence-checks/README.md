# 两个模型答案相同，怎样查出它们一起答错的地方？

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

两套模型对 20 份模拟报告中的 17 份给出相同答案。如果只核对另外 3 份，就会漏掉 2 份共同错误。加入一份两者答案一致、原始报告缺失的样本后，一致率变成 18/21。能对照原文的仍是 17 份，其中 15 份相符。

## 动手试一遍

在这个目录中运行下面三条命令。第一条只做模型复核，第二条跑完全部 12 题，第三条检查 21 个预期结果和边界情况。[程序](review.py)只需 Python 3.8 或更新版本，和 `data` 放在一起即可离线运行。[测试文件](test_review.py)列出了会改变结果的条件。

```sh
python3 review.py model-review
python3 review.py
python3 -m unittest -v test_review
```

每一题都可以改自己的模拟输入。先复制一份目录再试，保留原件用于跑基准测试。终端按表中顺序输出数值，有些表格的第一列另加了中文行名。短横线表示没有可算的分母、关联或数值。零表示查到的记录数为零。所有案例仅演示信息系统中的数据关系。

## 缺原文的一致结果怎么计？

`python3 review.py model-review`

[模拟输入](data/model-review.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/model-review#replay)

| 两模型一致 | 核实后相符 | 共同错误 | 一致但缺原文 |
| --- | --- | --- | --- |
| 17/20 | 15/17 | 2 | 0 |
| 18/21 | 15/17 | 2 | 1 |

把 `extra_unverified_agreements` 从 1 改为 3。两套模型在 20/23 份上结论相同。仍有 2 份确认出错、3 份无法核实。

## 交班时谁接下了 R8？

`python3 review.py alert-ownership`

[模拟输入](data/alert-ownership.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/alert-ownership#replay)

| R8 截至 | 甲班查看 | 乙班接手 | 完成记录 |
| --- | --- | --- | --- |
| 17:03 | 1 | 0 | 0 |
| 17:04 | 2 | 0 | 0 |
| 17:05 | 2 | 1 | 0 |

把最后一条记录的 `accepted` 改成 `opened`。即使乙班也打开了报告，17:05 的接手数仍为 0。看不到完成记录时，实际处理情况未知。

## 归档后追加的说明指向哪份文书？

`python3 review.py archive-addendum`

[模拟输入](data/archive-addendum.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/archive-addendum#replay)

| 核对时点 | 文书数 | 补记数 | 有原文关联 |
| --- | --- | --- | --- |
| 6 日 18:00 | 1 | 0 | — |
| 7 日 09:00 | 2 | 1 | 1/1 |
| 移除指向后 | 2 | 1 | 0/1 |

把 A1 的 `parent` 改成不存在的 D8。7 日能读到两份文书，补记却无法关联到 D9。6 日的快照仍只有一份。

## 两条登记都有号码，为什么还会串号？

`python3 review.py newborn-identifiers`

[模拟输入](data/newborn-identifiers.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/newborn-identifiers#replay)

| 配对方式 | T1（E1） | T2（E2） | 就诊相符 |
| --- | --- | --- | --- |
| 按返回顺序 | F2 | F1 | 0/2 |
| 按就诊号 | F1 | F2 | 2/2 |

交换 `returned` 两项的顺序。按到达顺序配对的成绩会变，按 E1、E2 配的结果仍为 2/2。只有家庭联系信息的通知不参与自动配号。

## 哪条退回通知需要人工核查？

`python3 review.py order-replacement`

[模拟输入](data/order-replacement.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/order-replacement#replay)

| 退回通知 | 09:06 受理 | 09:07 退回 | 通知匹配 |
| --- | --- | --- | --- |
| 有申请号 | B11 | A10 | 2/2 |
| 无申请号 | B11 | — | 1/2 |

把 `drop_id_at` 改成 `09:06`。无法归属的通知变成第一条，仍然只有 1/2 能匹配。原始模拟中 B11 已受理。

## 收到两条回执，三个下游任务取消了几个？

`python3 review.py cancel-in-flight`

[模拟输入](data/cancel-in-flight.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/cancel-in-flight#replay)

| 已确认的任务 | 回执数 | 取消覆盖 | 仍待核对 |
| --- | --- | --- | --- |
| C7 + C7 | 2 | 1/3 | T7 + B7 |
| C7 + T7 | 2 | 2/3 | B7 |

将第二批中的 T7 换成 B7。覆盖仍为 2/3，待核项变成 T7。若把两条都改为 C7，去重后只确认 1 项。

## 两条 16:00 待办一定是重复生成吗？

`python3 review.py standing-order`

[模拟输入](data/standing-order.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/standing-order#replay)

| 排程 | 原计划时点数 | 待办行数 | 重复行数 |
| --- | --- | --- | --- |
| 重跑前 | 3 | 1 | 0 |
| 重复生成后 | 3 | 2 | 1 |

把 `extra` 中的申请号 P1 改成 P2。两条待办属于不同申请，重复数回到 0。此处只检查相同申请在同一计划时点有几条待办。

## 同一个 007，在两个院区各是什么意思？

`python3 review.py local-code-collision`

[模拟输入](data/local-code-collision.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/local-code-collision#replay)

| 可定位 | 项目甲 | 项目乙 | 待核 |
| --- | --- | --- | --- |
| 10/10 | 4 | 6 | 0 |
| 10/11 | 4 | 6 | 1 |

交换 `dictionary` 中两行的顺序，甲 4 条、乙 6 条保持不变。再把 `extra` 的空来源改为 `West`，乙变成 7 条。

## 2 和 2000 在什么条件下能比较？

`python3 review.py unit-equivalence`

[模拟输入](data/unit-equivalence.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/unit-equivalence#replay)

| 第 2 行单位 | 第 1 行（mg/L） | 第 2 行（mg/L） | 可纳入比较 |
| --- | --- | --- | --- |
| 保留 | 2000 | 2000 | 2/3 |
| 清空 | 2000 | — | 1/3 |

把第 3 行的空方法改成 M。即使第 2 行丢失单位，还有 2/3 能按同一个方法和可换算的单位比较。程序只处理这道题的两种质量浓度单位。

## 回执慢两秒，时钟偏差的范围会变多大？

`python3 review.py partner-handoff`

[模拟输入](data/partner-handoff.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/partner-handoff#replay)

| A 往返（秒） | B 快至少（秒） | B 快至多（秒） | B 写入耗时（秒） |
| --- | --- | --- | --- |
| 4 | 118 | 122 | 30 |
| 6 | 116 | 122 | 30 |

第一行假设回执在 4 秒返回，第二行改成 6 秒。让 `write_b_s` 从 152 变成 162。接收端写入耗时变成 40 秒，偏差区间不变。两端时钟各自稳定，往返消息按 T8 配对。

## 联网全能打开，离线会少几份？

`python3 review.py export-readability`

[模拟输入](data/export-readability.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/export-readability#replay)

| 只有外链 | 离线可读 | 联网可读 | 离线可读率 |
| --- | --- | --- | --- |
| 3 | 17/20 | 20/20 | 85% |
| 4 | 16/20 | 20/20 | 80% |

从 `external_only` 中去掉 D20，保留应交清单。两行联网可读都降到 19/20，离线结果不变。这里用有无内嵌正文模拟离线可读性，实际验收还应逐份打开。

## 第五份公告能证明项目上线吗？

`python3 review.py award-evidence`

[模拟输入](data/award-evidence.json) · [查看原题与依据](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/award-evidence#replay)

| 文件数 | 有合同 | 有清点记录 | 有运行日期 |
| --- | --- | --- | --- |
| 4 | 1/2 | 0/2 | 0/2 |
| 5 | 1/2 | 1/2 | 0/2 |

把 `extra` 的 `inventory` 改为 `contract`，仍指向一包。合同公告增加，合同覆盖仍为 1/2。两包都查不到运行日期，真实上线数量未知。
