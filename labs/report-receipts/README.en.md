# Can an old receipt confirm delivery of a corrected lab report?

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

No. Both receipts can refer to the original lab report. Check the message ID and response code to see whether the hospital system accepted the correction.

M1 carries the original R1 at 09:00. M2 carries correction R2 at 09:10. The two outbound IDs are distinct. Treat the three scenarios independently. Do not pool the six rows.

Keep the 09:02 response fixed at M1 ok. Change only the 09:12 response. Switching the ID from M1 to M2 raises coverage from 1/2 to 2/2. Switching the code for M2 to fatal-error cuts the number of successful messages from two to one. None of the three scenarios records anyone reading R2.

Open [responses.csv](responses.csv) and group by scenario. Count distinct identifier values in each group, then count again using only rows where code is ok. Divide each count by two. Enter “Unknown” in the last column because there are no viewing events.

| Case | 09:12 response | Answered | Processed successfully | R2 read |
| --- | --- | --- | --- | --- |
| A | M1 ok | 1/2 | 1/2 | Unknown |
| B | M2 ok | 2/2 | 2/2 | Unknown |
| C | M2 fatal-error | 2/2 | 1/2 | Unknown |

In this directory run the [script](receipts.py) and [tests](test_receipts.py) with Python 3.8 or later. Only the standard library is needed.

```bash
python3 receipts.py
python3 -m unittest test_receipts
```

Change fatal-error to transient-error in the second row of C. Run the script again. The counts stay the same but the error is now temporary. Restore the CSV before running the six tests.

This example uses two FHIR R4 fields. Match MessageHeader.response.identifier to the original MessageHeader.id. Then check response.code. An ok response indicates successful processing. A fatal-error signals rejection due to a content issue. Both fractions count distinct message IDs out of the two sent. Evidence of reading requires a separate record.

All records are fictional. This CSV projects selected response fields. It omits the rest of the FHIR message. The scoring rules are specific to this example.

[MessageHeader.response.identifier](https://hl7.org/fhir/R4/messageheader-definitions.html#MessageHeader.response.identifier) · [Response codes](https://hl7.org/fhir/R4/codesystem-response-code.html)

[Worked example on MiForum](https://beta.miforum.net.cn/en/medical-informatics/knowledge/report-delivery#replay)
