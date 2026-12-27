# 同一个编号还能沿用吗？六道医院信息系统验收题

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

先看开单日。甲院 420 号在 3 月 1 日之前归 A，3 月 2 日起归 B。2 月 27 日开的申请在 3 月 3 日回传，仍可追到 A。若只查今天的号码表，就会把结果给 B。

以下是六组虚构的验收数据。每题只改一个条件，先预测变化，再核对数字。表中「—」表示没有相应编号或暂时无法比较。记录、费用和判断条件仅供练习。实际项目要核对本地约定和原始证据。

在本目录运行下面三条命令。只需 Python 3.8 或以上版本。第一条重算第一题，第二条依次输出全部六题的数值列，第三条运行 23 项检查。[计算程序](changes.py)从本地读取 JSON，[测试](test_changes.py)还会故意改动日期、版本和费用。请保留原件，改动时另存一份副本。

~~~sh
python3 changes.py identity-reuse
python3 changes.py
python3 -m unittest -v test_changes
~~~

## 1. 改成 3 月 1 日开单会怎样？

H1 和 H2 都使用 420。先按机构和号码筛选，再用开单日查发号区间。开始日计入，结束日不计。这份模拟数据给 H1 留出 3 月 1 日的空档。没有日期、出现重叠区间或原申请与匹配结果冲突，都留待核实。

| 模拟开单日 | 有效区间数 | 归档至 | 待核数 |
| --- | ---: | ---: | ---: |
| 2026-02-27 | 1 | A | 0 |
| 2026-03-01 | 0 | — | 1 |
| 无日期 | 0 | — | 1 |

[模拟输入](data/identity-reuse.json) · [官网原题与复算](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/identity-reuse#replay)

## 2. 拆回两份档案，为什么 6 行仍可能少 1 次就诊？

原始清单有 A1、A2、B1、B2、B3，合并后又有 C1。第二行的 6 条记录里 A2 重复，C1 缺失。把 C1 放入待核队列后，6 个编号才各出现一次。把 A2 整条挪给 B，计数仍然过关。归属要另查原始凭据。

| 拆分清单 | 行数 / 唯一数 | 重复编号 | 缺失编号 |
| --- | ---: | ---: | ---: |
| 漏一条 | 5 / 5 | — | C1 |
| 错放 A2 | 6 / 5 | A2 | C1 |
| 双写 C1 | 7 / 6 | C1 | — |
| C1 待核 | 6 / 6 | — | — |

[模拟输入](data/identity-unmerge.json) · [官网原题与复算](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/identity-unmerge#replay)

## 3. 旧码 P 拆成 P1 和 P2，为什么总数多了 1？

旧目录的 8 条 P 中，3 条可归 P1，4 条可归 P2，r8 待核。另有 5 条 Q 不变。给 r8 补齐依据后，应将它从待核移入 P2。双重映射和忘记移出待核都会产生 14 行，对照 r8 才能区分。

| r8 的去向 | P1 + P2 + Q | 待核 | 总数 |
| --- | ---: | ---: | ---: |
| 待核 | 3 + 4 + 5 | 1 | 13 |
| 转入 P2 | 3 + 5 + 5 | 0 | 13 |
| P1 和 P2 | 4 + 5 + 5 | 0 | 14 |
| P2 和待核 | 3 + 5 + 5 | 1 | 14 |

[模拟输入](data/terminology-retirement.json) · [官网原题与复算](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/terminology-retirement#replay)

## 4. 结果 R6 收到两次，应该保存几个版本？

本例中 O71 在切换后对应 N18。每条消息依次记录旧申请号、结果号、版本和被更正的版本。相同版本重发只记一份结果。第 2 版指向第 1 版时，两版都要保留。移除 O71 的对应关系后，两次接收都留待核实。

| R6 的情形 | 接收次数 | 归档版本数 | 待核消息 |
| --- | ---: | ---: | ---: |
| 同版重发 | 2 | 1 | 0 |
| 更正为第 2 版 | 2 | 2 | 0 |
| 无对照 | 2 | 0 | 2 |

[模拟输入](data/cutover-order.json) · [官网原题与复算](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/cutover-order#replay)

## 5. 网关确认 1000 次，撤销生效了吗？

996 次查询加新开、修改、撤销、补发各一次，共 1000 次请求。每次撤销后都用同一申请号回查。第二轮网关已确认，接收端仍为 active。第三轮补发后才改为 revoked。这次恢复单列，首次撤销仍是 0/1。

| 模拟轮次 | 网关确认 | 首次撤销生效 | 补发恢复数 |
| --- | ---: | ---: | ---: |
| 缺回执 | 999/1000 | 0/1 | 0 |
| 有回执 | 1000/1000 | 0/1 | 0 |
| 补发后恢复 | 1000/1000 | 0/1 | 1 |

[模拟输入](data/interface-sampling.json) · [官网原题与复算](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/interface-sampling#replay)

## 6. 云病历迁出演练费加到多少，两家才打平？

本题单位为万元。按三整年和期末迁出一次计算，不折现。甲的基础总价为 6 + 3 × 8 + 4，乙为 3 + 3 × 9 + 1。两家范围相同且乙的演练费多 3 万元时打平。若影像是否包含在交付里还没确定，最后一行暂不比较。

| 演练费 甲 / 乙 | 甲合计 | 乙合计 | 乙减甲 |
| --- | ---: | ---: | ---: |
| 0 / 0 | 34 | 31 | -3 |
| 0 / 3 | 34 | 34 | 0 |
| 0 / 5 | 34 | 36 | 2 |
| 范围待核 | — | — | — |

[模拟输入](data/subscription-cost.json) · [官网原题与复算](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/subscription-cost#replay)
