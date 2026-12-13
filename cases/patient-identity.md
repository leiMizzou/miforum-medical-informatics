# 01/07 · 患者主索引 · Patient IDs

[蜜蜂会 MiForum](../README.md) · [繁體中文](../README.zh-Hant.md) · [English](../README.en.md)

## 甲乙两院都发过 0007。再导入甲院的 7，能合并吗？

[患者主索引（MPI）如何识别同号患者？](https://beta.miforum.net.cn/medical-informatics/knowledge/patient-identity)

甲乙兩院都發過 0007。再匯入甲院的 7，能合併嗎？

[患者主索引（MPI）如何識別同號患者？](https://beta.miforum.net.cn/zh-hant/medical-informatics/knowledge/patient-identity)

Two issuers use 0007. Can we safely merge it with 7?

[Patient matching when two hospitals issue the same ID](https://beta.miforum.net.cn/en/medical-informatics/knowledge/patient-identity)

## 动手验证 · 實作 · Try it

数据均为虚构。下载仓库后，在 [knowledge_lab.py](../knowledge_lab.py) 所在目录用 Python 3.8+ 运行下方代码。

資料均為虛構。下載儲存庫後，請在程式所在目錄執行下方程式碼。

All inputs are synthetic. Run the following code from the repository root with Python 3.8 or later. No external packages are required.

```python
from knowledge_lab import identifiers

rows = [("A", "0007"), ("B", "0007"), ("A", "0007")]
by_issuer = identifiers(rows)
print(len(by_issuer), by_issuer[("A", "0007")])
print(len(identifiers(rows + [("A", "7")])))
```

## 运行结果 · 執行結果 · Expected output

```text
2 2
3
```

甲院的 0007 出现两次，仍只占一个键。保留前导零后，7 成了第三个键。键的数量不能用来推断有几位患者。

甲院的 0007 出現兩次，仍只佔一個鍵。保留前導零後，7 成了第三個鍵。鍵的數量無法說明有幾位病人。

Issuer A sent 0007 twice. Keeping leading zeros makes 7 a third key. The number of people remains unknown.

[全部练习](../README.md) · [全部練習](../README.zh-Hant.md) · [All seven labs](../README.en.md)
