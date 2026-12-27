# How do you find the mistakes two models make together?

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

Two models agree on 17 of 20 synthetic reports. Checking only the other three misses two shared errors. Add one report on which they agree but the original is missing. Agreement rises to 18/21. Only 17 agreements can still be checked against the original, and 15 of those match.

## Try it locally

Run the commands below in this directory. The first runs the model review, the second runs all 12 exercises, and the third runs 21 tests. [The program](review.py) uses the Python 3.8+ standard library and the adjacent `data` directory. It works offline. [The tests](test_review.py) show what changes the result.

```sh
python3 review.py model-review
python3 review.py
python3 -m unittest -v test_review
```

Each exercise has its own synthetic input. Edit a copy of the directory and keep the original for the tests. Terminal rows follow the tables below. Some tables add descriptive row labels. A dash means the denominator, link or value is unavailable. Zero means no records were counted. These exercises demonstrate data relationships in information systems.

## What belongs in the verified group?

`python3 review.py model-review`

[Synthetic input](data/model-review.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/model-review#replay)

| Agreement | Source match | Shared errors | Missing source |
| --- | --- | --- | --- |
| 17/20 | 15/17 | 2 | 0 |
| 18/21 | 15/17 | 2 | 1 |

Change `extra_unverified_agreements` from 1 to 3. The models agree on 20/23, with two confirmed shared errors and three agreements still unverified.

## Who took over R8 at the shift change?

`python3 review.py alert-ownership`

[Synthetic input](data/alert-ownership.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/alert-ownership#replay)

| R8 as of | A opens | B accepts | Completions |
| --- | --- | --- | --- |
| 17:03 | 1 | 0 | 0 |
| 17:04 | 2 | 0 | 0 |
| 17:05 | 2 | 1 | 0 |

Change the last `accepted` event to `opened`. At 17:05, shift B has viewed the report but its recorded acceptances stay at zero. The actual outcome is unknown.

## Which document does the addendum refer to?

`python3 review.py archive-addendum`

[Synthetic input](data/archive-addendum.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/archive-addendum#replay)

| Snapshot | Documents | Addenda | Linked to original |
| --- | --- | --- | --- |
| Day 6, 18:00 | 1 | 0 | — |
| Day 7, 09:00 | 2 | 1 | 1/1 |
| Link removed | 2 | 1 | 0/1 |

Set the `parent` of A1 to the absent D8. Two documents remain visible on day 7, but the note no longer points to D9. The snapshot on day 6 still contains one document.

## Can two complete registrations both be wrong?

`python3 review.py newborn-identifiers`

[Synthetic input](data/newborn-identifiers.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/newborn-identifiers#replay)

| Pairing | T1 (E1) | T2 (E2) | Correct links |
| --- | --- | --- | --- |
| Arrival order | F2 | F1 | 0/2 |
| Encounter ID | F1 | F2 | 2/2 |

Reverse `returned`. Matching by arrival changes, but joining by encounter E1 and E2 stays at 2/2. A message with only family contact details is left unpaired.

## Which order does a late return belong to?

`python3 review.py order-replacement`

[Synthetic input](data/order-replacement.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/order-replacement#replay)

| Return notice | 09:06 accepted | 09:07 returned | Matched |
| --- | --- | --- | --- |
| With ID | B11 | A10 | 2/2 |
| ID missing | B11 | — | 1/2 |

Set `drop_id_at` to `09:06`. The first notice now lacks a match. Coverage stays at 1/2. The original example records an acceptance for B11.

## How many cancellations do two replies prove?

`python3 review.py cancel-in-flight`

[Synthetic input](data/cancel-in-flight.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/cancel-in-flight#replay)

| Confirmed tasks | Replies | Covered | Pending |
| --- | --- | --- | --- |
| C7 + C7 | 2 | 1/3 | T7 + B7 |
| C7 + T7 | 2 | 2/3 | B7 |

Replace T7 with B7 in the second batch. Coverage stays at 2/3, and T7 is pending. Set both to C7 and only one cancellation is confirmed.

## Are both 16:00 tasks duplicates?

`python3 review.py standing-order`

[Synthetic input](data/standing-order.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/standing-order#replay)

| Schedule | Original slots | Pending rows | Extra rows |
| --- | --- | --- | --- |
| Before rerun | 3 | 1 | 0 |
| After duplicate | 3 | 2 | 1 |

Change the order in `extra` from P1 to P2. There are still two pending rows, now for distinct orders. Duplicate rows for the same order and time drop to zero.

## Why do two sites use 007 for different items?

`python3 review.py local-code-collision`

[Synthetic input](data/local-code-collision.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/local-code-collision#replay)

| Mapped | Item A | Item B | Unresolved |
| --- | --- | --- | --- |
| 10/10 | 4 | 6 | 0 |
| 10/11 | 4 | 6 | 1 |

Reverse `dictionary`. Counts stay at four for A and six for B. Set the missing site in `extra` to `West` and B increases to seven.

## When can 2 and 2000 be compared?

`python3 review.py unit-equivalence`

[Synthetic input](data/unit-equivalence.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/unit-equivalence#replay)

| Row 2 unit | Row 1 (mg/L) | Row 2 (mg/L) | Eligible rows |
| --- | --- | --- | --- |
| Present | 2000 | 2000 | 2/3 |
| Missing | 2000 | — | 1/3 |

Set the missing method on row 3 to M. Even if row 2 loses its unit, 2/3 now meet the criteria. The conversion table covers only the two mass concentration units in this example.

## How does a later reply change the range of possible clock offsets?

`python3 review.py partner-handoff`

[Synthetic input](data/partner-handoff.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/partner-handoff#replay)

| A round trip (s) | B ahead, min (s) | B ahead, max (s) | B write delay (s) |
| --- | --- | --- | --- |
| 4 | 118 | 122 | 30 |
| 6 | 116 | 122 | 30 |

The reply takes four seconds in the first row and six in the second. Change `write_b_s` from 152 to 162. The local write delay rises to 40 seconds. Both offset intervals stay the same. This assumes stable clocks and a matching T8 exchange.

## Why check the export offline?

`python3 review.py export-readability`

[Synthetic input](data/export-readability.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/export-readability#replay)

| Links only | Offline | Online | Offline rate |
| --- | --- | --- | --- |
| 3 | 17/20 | 20/20 | 85% |
| 4 | 16/20 | 20/20 | 80% |

Remove D20 from `external_only` but leave it in the expected set. Both online counts fall to 19/20, with no change offline. Embedded text stands in for offline readability here. Actual files still need to be opened.

## Does a fifth notice establish that the system went live?

`python3 review.py award-evidence`

[Synthetic input](data/award-evidence.json) · [Original exercise and sources](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/award-evidence#replay)

| Documents | Contract | Inventory | Go-live date |
| --- | --- | --- | --- |
| 4 | 1/2 | 0/2 | 0/2 |
| 5 | 1/2 | 1/2 | 0/2 |

Change `inventory` in `extra` to `contract` for the same lot. Another contract notice still covers only 1/2 lots. Neither lot has an operating date, so the actual number live is unknown.
