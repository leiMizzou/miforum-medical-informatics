# 就医助手说预约成功，哪条记录能作数？

[繁體中文](README.zh-Hant.md) · [English](README.en.md) · [原文](https://beta.miforum.net.cn/articles/post_dbad65cdaddc40c183dc7970662562c6)

同一条「请求超时」，有的预约已经生效，有的仍查不到结果。怎样验收一位会发提醒的 AI 就医助手？

先打开 [14 行模拟记录](snapshots.csv)，遮住下方答案。C 和 D 看到的都是超时，E 在取消后又收到旧提醒。三位用户现在分别能确认什么？

## 先判断，再复算

一组 `case` 代表一次预约尝试。`signal` 是界面线索，`requested_site` 是选择的院区。后四列是从预约系统读回的预约编号、院区、版本序号和状态。四列全空表示没有读回记录。

1. 按尝试分组，去掉完全相同的回报。看到余号只能说曾有可选时段。超时后没有查到记录，结果仍然未知。
2. 同一次尝试出现多个预约编号，交给人工核对。同一编号只比较其内部的版本序号。序号最大的两条记录若互相矛盾，也要人工核对。
3. 核对最新记录的院区。与申请不符时仍须人工核对。院区一致后，再用 `pending`、`booked`、`cancelled` 区分等待确认、预约成功和已取消。

|尝试|证据|本题答案|
|---|---|---|
|A|只看到号源|仅见余号|
|B|有申请号，系统仍在等确认|等待确认|
|C|请求超时，没有读回记录|未知|
|D|请求超时，南院第 2 版确认|已确认|
|E|北院第 2 版取消，第 1 版确认消息迟到|已取消|
|F|申请北院，却读到南院的确认|人工核对|
|G|同一编号和版本的确认重复返回|已确认一次|
|H|同一编号的第 2 版同时出现确认和取消|人工核对|
|I|一次请求查到两个预约编号|人工核对|

按尝试计，能确认的只有 D 和 G，合计 2/9。另有 3/9 需要人工核对。按行数统计会把 G 算两次，还会把 E 过期的确认算进去。这里的比例只用于检查样例。

## 翻转顺序再算一遍

把本目录下载到本地。在此目录用 Python 3.8 或更高版本运行 [核对脚本](appointment_check.py) 和 [测试](test_appointment_check.py)。只需标准库。

```sh
python3 appointment_check.py
python3 appointment_check.py --case E --reverse
python3 -m unittest -q
```

第二行应显示 `E  cancelled`。再把 F 的返回院区从 `south` 改为 `north`，预期确认数从 2 变为 3。还原样例后再运行测试。

## 说明与延伸

数据完全虚构。脚本只读取随附文件，不连接医院，也不会发起预约。请勿放入真实患者资料。

三个状态词参照 [HL7 FHIR R4 预约状态表](https://hl7.org/fhir/R4/codesystem-appointmentstatus.html)。本题的数字序号、分组方式和人工核对规则由练习约定。CSV 仅为教学格式，不能把实际系统的版本标识一律当成数字排序。

继续读[医疗智能体的预约核对](https://beta.miforum.net.cn/topics/medical-agents)、[医院信息系统集成练习](https://beta.miforum.net.cn/medical-informatics/knowledge/his-integration)或[医学人工智能的应用与评估](https://beta.miforum.net.cn/medical-ai)。
