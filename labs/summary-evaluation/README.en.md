# Why did only 30% of amended reports pass when 90% of all AI summaries passed?

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

Of 100 synthetic reports, 87 of 90 ordinary reports passed, compared with just 3 of 10 amended reports. **The ordinary group accounts for nine out of ten reports, so the overall 90/100 hides the low pass rate on amendments.** Giving each group half the weight while holding its pass rate fixed yields (87/90 + 3/10) ÷ 2 ≈ 63.3%.

[MiForum’s original exercise](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/ai-evaluation) supplies the group counts and the assumption about abstentions. The [100-row CSV](example.csv) is one synthetic example that fits those conditions. We invented the IDs, A/B markers and error assignments for teaching. It contains no patient data and tells us nothing about the performance of a real model or hospital.

| Group by required version | Pass rate on all cases | Answer coverage | Pass rate among answers |
| --- | ---: | ---: | ---: |
| Ordinary v1 | 87/90 = 96.7% | 90/90 = 100% | 87/90 = 96.7% |
| Amended v2 | 3/10 = 30.0% | 8/10 = 80.0% | 3/8 = 37.5% |
| All | 90/100 = 90.0% | 98/100 = 98.0% | 90/98 = 91.8% |

## Start with case 94

Find `case_id` 94. The summary copied marker B correctly but cited the old version v1. The required version is v2, so this case counts as one failure in the amended group. Grouping by the cited version would move these failures out of the very group we want to study.

- Cases 91–93 have both the required version and the correct marker.
- Cases 94–96 cite an outdated version. Cases 97–98 cite the required version but copy the wrong marker. A row with both errors counts once as a version mismatch.
- Cases 99–100 are abstentions. The exercise places them among the seven failures on amended reports. Excluding them leaves the numerator at 3 and reduces the denominator to 8. If everyone abstains, the pass rate among answers is undefined.

## Verify in a spreadsheet

Open the original CSV with column names in row 1. Enter the formula in G2 and fill down through G101. Only an answer with both a matching version and a matching marker scores 1.

~~~text
=IF(AND(D2="answer",E2=B2,F2=C2),1,0)
~~~

Enter these formulas in three empty cells. You should get 10 amended reports, 8 answers and 3 passes, in that order. Adjust argument separators for your locale if necessary.

~~~text
=COUNTIF(B2:B101,"v2")
=COUNTIFS(B2:B101,"v2",D2:D101,"answer")
=COUNTIFS(B2:B101,"v2",G2:G101,1)
~~~

**Change one cell.** On a copy, change column E for case 94 from v1 to v2. The amended group now has 4/10 passes, including 4/8 among answers. The overall count rises to 91/100. To distinguish stale input from a citation error, you also need to know which version the model received. Try [four records](../../report-version-lab.csv) with the [version checker](../../report_versions.py).

## Run offline

Save [score.py](score.py), [example.csv](example.csv) and [test_score.py](test_score.py) in the same directory. Run these commands there with Python 3.8 or newer and its standard library.

~~~sh
python3 score.py
python3 score.py --amended-percent 20
python3 score.py --export > regenerated.csv
python3 score.py --csv regenerated.csv
python3 -m unittest
~~~

The second command sets the hypothetical share of amended reports to 20%. Using the original rates gives 0.8 × 87/90 + 0.2 × 3/10 ≈ **83.3%**. Changing the mix alone can move the overall number. When comparing batches, show each group’s size, pass rate on all cases and abstention count.
