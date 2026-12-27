# Four citations for two claims. Which claims have evidence?

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

Read the [eight fictional events](events.csv) before looking at the table. The first four concern lab reports. The remaining four track a note. All timestamps are on the same day in the same time zone.

## Can the summary say the recipient confirmed the correction?

The summary says that R17 was corrected at 14:20 and the recipient confirmed the corrected version. To check the first claim, match both the correction and its time. To check the second, look for explicit confirmation of this version by the recipient. The denominator stays at two claims however many sources you cite.

| Source | Record | Corrected at 14:20 | Recipient confirmed R17 V2 |
| --- | --- | --- | --- |
| A | R17 draft V1 | No evidence | No evidence |
| B | R17 correction V2 | Supported | No evidence |
| C | Confirmation for R18 V2 | No evidence | Different report |
| D | R17 V2 sent | No evidence | Sent only |

Only B supports the first claim, for a score of 1/2. Replacing C with confirmation of R17 V1 leaves the score at 1/2. Change C again to explicit recipient confirmation of R17 V2 at 14:27 and the score rises to 2/2. When evidence is missing, say the records do not establish recipient confirmation of the correction. Citing B again earns no extra credit.

## Which version does the signing event reference?

S1 points to V2 of document NOTE. Someone saves V3 at 09:12. Sorting by the latest save returns V3. Following the document and version in S1 still returns V2. Remove N2 and try again. The lookup should report an unresolved reference.

The lookup only identifies the version linked by a simulated event. It cannot establish signature authenticity, legal effect or an institution’s archiving requirements.

## Run the example

Save the [data](events.csv), [program](evidence.py) and [nine tests](test_evidence.py) in the same folder. Run the following there with Python 3.8 or later. No network access is required.

```sh
python3 evidence.py
python3 -m unittest -v test_evidence
```

```text
Evidence: B / - (1/2)
Evidence: B / - (1/2)
Evidence: B / C (2/2)
S1 -> V2
```

The two sides of the slash list evidence IDs for each claim. A dash means no match. In this exercise `recipient_confirmed` records an explicit confirmation at or after 14:20. A `transport_receipt` only describes a technical response.

[Source on corrections and confirmation](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/ai-grounding#replay) · [Source on drafts and signing events](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/signed-draft#replay)

HL7 FHIR R4 describes [how to identify the original message in a response](https://hl7.org/fhir/R4/messageheader-definitions.html#MessageHeader.response.identifier) and [how a provenance record can refer to a particular version](https://hl7.org/fhir/R4/provenance-definitions.html#Provenance.target). This exercise supplies its own CSV layout and scoring rules.
