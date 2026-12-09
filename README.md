# 蜜蜂会 MiForum · 医学信息学动手练习

[繁體中文](README.zh-Hant.md) · [蜜蜂会医学信息学专题](https://beta.miforum.net.cn/medical-informatics)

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

蜜蜂会（MiForum）源自医学信息学论坛。社区整理医院信息化实务、AI 与行业交流的公开资料。[蜜蜂会沿革与出处](https://beta.miforum.net.cn/about)
