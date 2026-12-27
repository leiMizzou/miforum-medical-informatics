# 蜜蜂会 MiForum · 医学信息学动手练习

[English](README.en.md) · [繁體中文](README.zh-Hant.md) · [蜜蜂会医学信息学专题](https://beta.miforum.net.cn/medical-informatics)

## 七个医院信息系统小实验

从[蜜蜂会医学信息学知识库](https://beta.miforum.net.cn/medical-informatics/knowledge)选了七个问题。先预测结果，再用 [knowledge_lab.py](knowledge_lab.py) 核对。数据都是虚构的，只需 Python 3.8 或以上版本，无需联网或安装依赖。下载脚本后在同一目录运行。

```sh
python3 knowledge_lab.py
python3 knowledge_lab.py report-delivery
python3 -m unittest -v knowledge_lab
```

| 问题与原文 | 先想一想 | 运行后核对 | 对照练习 |
|---|---|---|---|
| [患者主索引](https://beta.miforum.net.cn/medical-informatics/knowledge/patient-identity) | 两院都发了 0007，甲院又传一次。 | 按发号体系与号码分组，得到两个键，计数为 2 和 1。 | [01 · 运行与解读](cases/patient-identity.md) |
| [医嘱分工](https://beta.miforum.net.cn/medical-informatics/knowledge/clinical-orders) | 改派后还没执行，谁应出现在执行人一栏？ | 显示问号。补上完成事件，才看到执行班组。 | [02 · 运行与解读](cases/clinical-orders.md) |
| [病案归档](https://beta.miforum.net.cn/medical-informatics/knowledge/record-archive) | 签署和归档各三份，为何还缺文书？ | 清单只有 C 的第一版，找不到已签署的第二版。 | [03 · 运行与解读](cases/record-archive.md) |
| [临床术语](https://beta.miforum.net.cn/medical-informatics/knowledge/clinical-terminology) | 同一缩写出现在检查目录和报告标题中。 | 两个本地项目名归到 test-7，孤立的缩写留待复核。 | [04 · 运行与解读](cases/clinical-terminology.md) |
| [HIS 集成](https://beta.miforum.net.cn/medical-informatics/knowledge/his-integration) | 申请 A17 连发两遍，再撤销一次。 | 待办数依次为 1、1、0。 | [05 · 运行与解读](cases/his-integration.md) |
| [迁移核对](https://beta.miforum.net.cn/medical-informatics/knowledge/data-portability) | 附件数量没变，旧报告却打开了更正版。 | 按报告和版本比对附件，定位到 R 的第一版。 | [06 · 运行与解读](cases/data-portability.md) |
| [报告送达](https://beta.miforum.net.cn/medical-informatics/knowledge/report-delivery) | 初版的回执来了两次，更正版发出了。 | 初版有接收证据，更正版只有发送记录，两版的阅读状态都未知。 | [07 · 运行与解读](cases/report-delivery.md) |

试着修改 `report_delivery()`。在 `rows = delivery(messages, events)` 前加一行 `events.append(("m2", "received"))`，再运行第二条命令。更正版现在有接收记录，阅读状态为什么仍是 `unknown`？试着把新增那行的 `m2` 改成 `m1`，观察哪一版受影响。第三条命令运行七项独立测试。

这些规则只用于演示数据关系。`test-7` 是虚构的本地编号，消息事件也不代表临床处理结果。

## 同一个编号还能沿用吗？六道医院信息系统验收题

一份 2 月开出的申请，3 月才回来。号码已经换人，报告该进哪份档案？试着改动开单日，再看[六道验收题的模拟输入和对照表](labs/change-checks/README.md)。

为什么有了两条回执，更正报告仍可能被拒收？对照[医院检验报告的三种回执](https://beta.miforum.net.cn/medical-informatics/knowledge/report-delivery#replay)和[可离线运行的复算示例](labs/report-receipts/README.md)。

## 两个模型都同意，错在哪里？

只复核分歧会漏掉两个共同错误。试试[12 个可以改动输入的小实验](labs/evidence-checks/README.md)，从模型复核、回执去重到导出文件的离线可读性。每个实验都有模拟数据、对照表和验证方法。

## 切换失败回退，净增 6 条能证明 13 个事件都恢复了吗？

8 条新增、3 条修改、2 条撤销。总数对上了，哪一笔没有恢复？ [下载与复算](labs/rollback-reconcile/README.md) · [回退对账原题与算式](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/rollback-reconcile#replay)

## AI 就医助手说「已预约」，怎么核实？

两次请求都超时，为什么只有一次能确认？用[九次模拟预约](labs/appointment-check/README.md)检查迟到的旧提醒、院区冲突和重复回报。先看表格，再反过来读一遍，核对结果是否改变。

## 医疗人工智能验收练习 · 两个 95% 能保证同一次达标吗？

首字和完整草稿各有 95 次按时返回，可能只有 90 次两项都按时。用 [100 条模拟点击](labs/paired-latency/example.csv) 逐行核对，试着改变两组超时的重合次数。[离线练习与 Python 脚本](labs/paired-latency/) · [算力预算原文中的例子](https://beta.miforum.net.cn/articles/post_3ef70002ce5d4942ba3de61f08f61f4f#section-11)

## 加练 · FHIR R4 检验报告引用

一张检验报告列了两项结果，你收到的数据包里也一定有两项吗？这个练习用一份完全虚构的报告，演示怎样逐条核对 FHIR R4 的资源引用。适合第一次阅读 FHIR JSON 的开发者。只需 Python 3，在本地运行即可。

[在 Google Colab 打开可运行练习](https://colab.research.google.com/drive/12aHc-JxvVC6oBY2pW3yG034z115yK5vX)。可逐格试验调换顺序、漏传一项与更正结果。

## 从报告找到两个结果

`report.json` 列出三个教学资源。一份 `DiagnosticReport` 的 `result` 引用了 `Observation/demo-a` 和 `Observation/demo-b`。两条 `Observation` 各自带有项目名称和示例值。打开文件，先猜一猜把资源的排列顺序调换会发生什么，然后运行：

```sh
python3 check_report.py report.json
```

应当看到两行：`Observation/demo-a -> demo value a` 和 `Observation/demo-b -> demo value b`。程序按「资源类型/id」查找目标，交换两个 Observation 的顺序不会改变结果。

## 亲手制造一次缺项

把文件另存为 `missing.json`，从数组里删掉 id 为 `demo-b` 的 Observation 对象，保留报告里的两条引用。运行 `python3 check_report.py missing.json`。第一项仍有值，第二项显示 `MISSING Observation/demo-b`，程序以状态码 1 退出。在实际交换中，这个现象只能说明当前这份数据里找不到被引用的资源；它不能告诉你检验是否执行过。

示例的输入格式是本地教学数组，只接受相对的 Observation 引用，检查范围限于此文件。绝对地址、Bundle 的 fullUrl 和临床结果解释均超出练习范围。

想对照标准，可以查 [HL7 FHIR R4 的 DiagnosticReport.result 定义](https://hl7.org/fhir/R4/diagnosticreport-definitions.html#DiagnosticReport.result)与 [Observation 资源](https://hl7.org/fhir/R4/observation.html)。示例数据也可以从[蜜蜂会官网下载（JSON）](https://beta.miforum.net.cn/assets/medical-informatics/miforum-r4-example.json)，并对照[导读中核对两条引用的段落](https://beta.miforum.net.cn/medical-informatics/fhir#resolve-references)。

## 一句话有四条引用，两项结论都站得住吗？

用 [8 行模拟事件](labs/claim-evidence/README.md) 核对更正和确认，再跟着签署事件找到对应的文书版本。

## 报告更正后，摘要引用了哪一版？

把 [report_versions.py](report_versions.py) 和 [四条虚构记录](report-version-lab.csv) 保存到同一文件夹。用 Python 3.8 或更高版本运行 `python3 report_versions.py`。先看取数是否滞后，再看引用是否与输入相符。版本一致时，仍要读原文检查内容。

`match → stale-input → check-citation → match`

[遮住答案自己判断](https://beta.miforum.net.cn/medical-ai#version-check) · [沿着报告查七个环节](https://beta.miforum.net.cn/medical-informatics#case-route)

## 医疗 AI 摘要总体通过率 90%，更正报告只有 30%？

用[100 份模拟报告](labs/summary-evaluation/README.md)查第 94 份的引用，再复算分组通过率。可用表格或 Python，试试把拒答单列后，为什么 3/10 会变成 3/8。

## 三份文书都签了，归档后能打开几份？

对照[六组模拟归档清单](labs/archive-manifest/README.md)，找出旧版本、重复行和打不开的文件。用表格或 Python 分别计算清单行数、版本匹配数和可读数。

再查[30 份附件](labs/attachment-match/README.md)。两份同样大小的文件互换后，怎样用两张表找出错挂的病案？

## 两项测试都通过了，能交班吗？

从一张设备巡检单入手，试试[三次交接练习](labs/software-factory/README.md)。把新建和导出连起来，再判断下一班应该验证哪一步。

## 从论坛合译到今天的练习

医学信息学论坛（MiForum）的网友曾一起翻译 HL7。朱若华、李明在[《MiForum论坛的十年纪事》](https://beta.miforum.net.cn/about/ten-years#hl7)中写下了这次协作的经过。早年的论坛使用 `bbs.miforum.net.cn`。今天，蜜蜂会在[官网](https://beta.miforum.net.cn/)发布这组练习的配套导读。[了解 MiForum 和蜜蜂会的关系](https://beta.miforum.net.cn/medical-informatics/miforum-history#forum-today)。
