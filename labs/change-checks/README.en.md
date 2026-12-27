# Can we reuse the ID? Six hospital system acceptance exercises

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

Start with the order date. Hospital H1 assigns number 420 to A before March 1 and to B from March 2. The result of a February 27 order arrives on March 3 and still belongs to A. Looking up only the current owner would send it to B.

Try changing one condition at a time. Predict which cell will change before running the example. A dash means no matching ID or no valid comparison. All records and costs are synthetic. Real deployments need their own agreements and source evidence.

Run these commands in this folder with Python 3.8 or newer. They reproduce the first case, print the data columns for all six cases, and run 23 tests. The [program](changes.py) reads local JSON files. The [tests](test_changes.py) exercise changes in dates, versions and prices. Keep a clean copy of the fixtures.

~~~sh
python3 changes.py identity-reuse
python3 changes.py
python3 -m unittest -v test_changes
~~~

## 1. What happens to an order dated March 1?

H1 and H2 both use 420. Filter by issuer and number, then look up the order date. Intervals include the first day and exclude the end date. March 1 is a gap for H1. Hold records with no date, overlapping intervals or a conflict with the original order.

| Order date | Intervals matched | Filed to | On hold |
| --- | ---: | ---: | ---: |
| 2026-02-27 | 1 | A | 0 |
| 2026-03-01 | 0 | — | 1 |
| No date | 0 | — | 1 |

[Synthetic input](data/identity-reuse.json) · [Original exercise on MiForum](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/identity-reuse#replay)

## 2. How can six rows still miss a visit?

The original charts hold A1, A2, B1, B2 and B3. C1 arrives after the merge. In the second run A2 appears twice and C1 is missing. Holding C1 for review restores one row per ID. Moving A2 from A to B would also pass the count check. Ownership requires a separate check against the source.

| Split | Rows / unique | Repeated | Missing |
| --- | ---: | ---: | ---: |
| Omitted | 5 / 5 | — | C1 |
| A2 in both | 6 / 5 | A2 | C1 |
| C1 in both | 7 / 6 | C1 | — |
| C1 on hold | 6 / 6 | — | — |

[Synthetic input](data/identity-unmerge.json) · [Original exercise on MiForum](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/identity-unmerge#replay)

## 3. Why does splitting code P add a row?

Of eight P rows, three map to P1, four to P2 and r8 awaits review. Five Q rows stay unchanged. Once the evidence arrives, move r8 from the hold list to P2. Mapping r8 to both codes or leaving it on hold as well as in P2 each gives 14 rows. Inspect r8 to tell them apart.

| Where r8 goes | P1 + P2 + Q | On hold | Total |
| --- | ---: | ---: | ---: |
| Hold | 3 + 4 + 5 | 1 | 13 |
| P2 | 3 + 5 + 5 | 0 | 13 |
| P1 and P2 | 4 + 5 + 5 | 0 | 14 |
| P2 and hold | 3 + 5 + 5 | 1 | 14 |

[Synthetic input](data/terminology-retirement.json) · [Original exercise on MiForum](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/terminology-retirement#replay)

## 4. Two receipts for R6. How many versions should we keep?

O71 maps to N18 after cutover. Each message contains the old order ID, result ID, version and predecessor. A repeated version produces one stored result. An explicit correction from version 1 to version 2 preserves both. Without a mapping for O71, hold both messages for review.

| R6 scenario | Receipts | Filed versions | On hold |
| --- | ---: | ---: | ---: |
| Same version | 2 | 1 | 0 |
| Amended to v2 | 2 | 2 | 0 |
| No match | 2 | 0 | 2 |

[Synthetic input](data/cutover-order.json) · [Original exercise on MiForum](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/cutover-order#replay)

## 5. The gateway acknowledged 1,000 requests. Did cancellation work?

Count 996 queries, one create, one change, one cancellation and one retry. Read the receiving system by the same order ID after each cancellation attempt. In the second run the gateway acknowledges the cancellation but the order stays active. In the third run the retry changes it to revoked. Count the recovery separately and keep the first result at 0/1.

| Test | Acknowledged | First cancellation applied | Recovered on retry |
| --- | ---: | ---: | ---: |
| No ACK | 999/1000 | 0/1 | 0 |
| ACK only | 1000/1000 | 0/1 | 0 |
| Recovery | 1000/1000 | 0/1 | 1 |

[Synthetic input](data/interface-sampling.json) · [Original exercise on MiForum](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/interface-sampling#replay)

## 6. What exit drill fee makes the two offers equal?

Use units of CNY 10,000, three full years, one exit and no discounting. The base totals are 6 + 3 × 8 + 4 for A and 3 + 3 × 9 + 1 for B. When the scope matches, B can charge 3 more than A for the drill before its advantage disappears. Leave the last comparison blank while imaging coverage remains unclear.

| Drill A / B | Total A | Total B | B minus A |
| --- | ---: | ---: | ---: |
| 0 / 0 | 34 | 31 | -3 |
| 0 / 3 | 34 | 34 | 0 |
| 0 / 5 | 34 | 36 | 2 |
| Scope unclear | — | — | — |

[Synthetic input](data/subscription-cost.json) · [Original exercise on MiForum](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/subscription-cost#replay)
