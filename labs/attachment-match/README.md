# 迁移后 30 份附件都能读，怎样找出挂错的两份？

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

先看接收清单的最后一列。每份附件都有内容，字节数也与源文件相同。**只有 28 份挂到了正确的病案下。** 对照[蜜蜂会原题与复算表](https://beta.miforum.net.cn/medical-informatics/knowledge/labs/missing-attachment#replay)，试着在看答案前找出两处错挂。

## 用两张表定位

[源清单](manifest.csv)列出 30 对病案号和附件编号。[接收记录](observed.csv)给出同一批附件在初次接收、补齐、互换后的内容。每一格短文本代表一份完整的虚构文件。横杠表示找不到文件，空单元格表示找到了一个零字节文件。

1. 按 `record` 和 `attachment` 两列一起查找。用源清单确定分母。接收记录即使少一行，分母仍是 30。
2. 先查非空，再按 UTF-8 比较字节数，最后逐项比较实际内容。对照同一份源清单，分别检查三个阶段。
3. 比较 R08 和 R19。如果只比较两批文件内容的集合，交换前后也看不出变化。

| 病案号 / 附件编号 | 原文 | 初次接收 | 补齐 | 互换 |
| --- | --- | --- | --- | --- |
| R08 / A08 | DOC-08 | 找不到 | DOC-08 | DOC-19 |
| R19 / A19 | DOC-19 | 零字节 | DOC-19 | DOC-08 |

这两个文本都是 6 字节。第一次的 28/30 是非空件数，最后一次的 28/30 是内容和病案对应正确的件数。初次接收时，逐项完全匹配的也只有这 28 份。

## 离线复算

将两张表和[核对程序](attachments.py)、[九项测试](test_attachments.py)放在同一目录。用 Python 3.8 或更高版本运行，无需安装其他包。

```sh
python3 attachments.py
python3 -m unittest -q test_attachments
```

```text
stage | nonempty | same size | matched | exceptions
received | 28/30 | 28/30 | 28/30 | R08/A08 missing, R19/A19 empty
repaired | 30/30 | 30/30 | 30/30 | -
swapped | 30/30 | 30/30 | 28/30 | R08/A08 wrong, R19/A19 wrong
```

还可以删去接收表中的 R08 这一行再试。补齐列会变成 29/30。程序会标出缺失项。同一对编号重复或多出未知编号时，程序停止并提示检查输入。

[HL7 FHIR R4 的 Attachment.size](https://hl7.org/fhir/R4/datatypes-definitions.html#Attachment.size) 描述文件字节数。上述数据、三个阶段和评分规则是教学示例。实际核对还取决于原始清单是否可靠。此处未测试真实文档的渲染、页数或临床内容。
