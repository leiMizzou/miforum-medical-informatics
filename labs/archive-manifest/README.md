# 三份文书都签了，归档后能打开几份？

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

**先试着找出唯一一种版本全对、可读数仍为 2 的情形。** 假设签署清单上有 A1、B1 和 C2。字母标注文书，数字标注版本。归档时有人多交了一次 A1，有人交来了 C1。只看总数，两种错误都会漏掉。

## 用表格核对

打开 [18 行模拟数据](manifest.csv)，按 `scenario` 分组。每组先数行，再把 `document` 和 `version` 两列放在一起与签署清单比对。每个签署版本最多算一次。最后只保留 `readable` 为 1 的行，重新比对。只要同一版本有一份能打开，就算可读。

| 场景 | 行数 | 匹配 | 可读 | 如何解释 |
| --- | ---: | ---: | ---: | --- |
| missing | 2 | 2/3 | 2/3 | 少了 C2 |
| old | 3 | 2/3 | 2/3 | C1 不能代替 C2 |
| duplicate | 3 | 2/3 | 2/3 | A1 重复，C2 依然缺失 |
| unreadable | 3 | 3/3 | 2/3 | 清单有 C2，打开失败 |
| complete | 3 | 3/3 | 3/3 | 三个签署版本都能打开 |
| retained | 4 | 3/3 | 3/3 | 还保留了旧版 C1 |

## 用 Python 复算

把 [程序](archive_manifest.py)、[数据](manifest.csv) 和 [测试](test_archive_manifest.py) 放在同一目录。使用 Python 3.8 或更高版本，无需联网或安装其他包。

```sh
python3 archive_manifest.py
python3 -m unittest -v test_archive_manifest
```

输出的 `missing` 表示清单缺失的签署版本，`unavailable` 表示已匹配却打不开的版本。也可以把页面下载的单组 CSV 路径加在程序名后面。试着给 unreadable 补一行 `unreadable,C,2,1`。会得到 4 行、3 个匹配和 3 个可读。

本练习只用虚构数据，可读状态由样本给出。它没有读取真实病历，也不判断文件内容、签名效力或归档合规性。

[蜜蜂会医学信息学知识库 · 病历与病案](https://beta.miforum.net.cn/medical-informatics/knowledge/record-archive#evidence)
