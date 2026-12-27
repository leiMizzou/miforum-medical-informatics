# MiForum · Medical informatics labs

[简体中文](README.md) · [繁體中文](README.zh-Hant.md)

## Seven small hospital information system experiments

Explore the [MiForum medical informatics knowledge base](https://beta.miforum.net.cn/en/medical-informatics/knowledge) with [knowledge_lab.py](knowledge_lab.py). Predict each result, then check it. All examples are synthetic. Download the script and run these commands in its directory with Python 3.8 or newer. No packages or network access are needed.

```sh
python3 knowledge_lab.py
python3 knowledge_lab.py report-delivery
python3 -m unittest -v knowledge_lab
```

| Topic and guide | Predict the outcome | Check the result | Worked example |
|---|---|---|---|
| [Patient identifiers](https://beta.miforum.net.cn/en/medical-informatics/knowledge/patient-identity) | Two issuers send 0007. One sends it again. | Two namespace and number pairs occur 2 and 1 times. The number of people is unknown. | [01 · Run and interpret](cases/patient-identity.md) |
| [Order roles](https://beta.miforum.net.cn/en/medical-informatics/knowledge/clinical-orders) | A request is reassigned before completion. | The actual performer stays unknown until completion is recorded. | [02 · Run and interpret](cases/clinical-orders.md) |
| [Archiving](https://beta.miforum.net.cn/en/medical-informatics/knowledge/record-archive) | Three documents signed, three archived. What is missing? | The archive has C version 1 but lacks signed version 2. | [03 · Run and interpret](cases/record-archive.md) |
| [Terminology](https://beta.miforum.net.cn/en/medical-informatics/knowledge/clinical-terminology) | Compare two catalog labels and a report title. | Both labels map to local test-7. The abbreviation alone needs review. | [04 · Run and interpret](cases/clinical-terminology.md) |
| [HIS integration](https://beta.miforum.net.cn/en/medical-informatics/knowledge/his-integration) | Submit A17 twice, then cancel once. | The pending counts are 1, 1, 0. | [05 · Run and interpret](cases/his-integration.md) |
| [Data portability](https://beta.miforum.net.cn/en/medical-informatics/knowledge/data-portability) | The file count matches but an old report opens a new attachment. | Comparing bytes by report and version locates R version 1. | [06 · Run and interpret](cases/data-portability.md) |
| [Report delivery](https://beta.miforum.net.cn/en/medical-informatics/knowledge/report-delivery) | The original receipt arrives twice after the correction was sent. | Only v1 has receipt evidence. Viewing is unknown for both. | [07 · Run and interpret](cases/report-delivery.md) |

Inside `report_delivery()`, insert `events.append(("m2", "received"))` just before `rows = delivery(messages, events)`. Rerun the second command. Why is viewing still `unknown` for the correction? Change the added message ID to `m1` and compare. The third command runs seven independent tests.

These local rules illustrate data relationships. `test-7` is a fictional catalog ID. Message events alone cannot establish clinical follow-up.

## Can we reuse the ID? Six hospital system acceptance exercises

A February order returns in March after its number has been reassigned. Which record should receive the result? Change the order date and compare the [inputs and outcomes for six exercises](labs/change-checks/README.en.md).

How can the system reject a correction even with two receipts on file? Compare [three responses to a hospital lab report](https://beta.miforum.net.cn/en/medical-informatics/knowledge/report-delivery#replay) and [reproduce the counts offline](labs/report-receipts/README.en.md).

## What can two models get wrong together?

Start with two errors a disagreement review would miss. [Twelve small experiments](labs/evidence-checks/README.en.md) let you change one condition in a model review, a cancellation log or an offline export. Each has its own synthetic data and a table to check against.

## After a failed cutover, can a net gain of six hide a missing edit?

Eight additions, three edits and two cancellations. The counts match. Which edit failed? [Run the exercise](labs/rollback-reconcile/README.en.md) · [Worked example and calculation](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/rollback-reconcile#replay)

## Did the AI assistant actually book an appointment?

Two attempts time out. Only one is confirmed. Inspect [nine synthetic booking attempts](labs/appointment-check/README.en.md) for late reminders, conflicting sites and repeated messages. Reverse the order and compare your conclusions.

## Testing a medical AI system with two deadlines

The first character and the full draft can each arrive on time in 95 of 100 requests while only 90 requests meet both deadlines. Check the [100 simulated clicks](labs/paired-latency/example.csv) and vary the overlap between the two sets of late requests. [Offline Python exercise](labs/paired-latency/) · [Hospital capacity planning example](https://beta.miforum.net.cn/en/articles/post_3ef70002ce5d4942ba3de61f08f61f4f#section-11)

## A separate exercise with FHIR R4 references

[Download the synthetic report](report.json) and [the reference checker](check_report.py). Run `python3 check_report.py report.json` to trace both local references. Reorder the resources, then remove one observation while keeping both references. Compare the output with the [FHIR guide](https://beta.miforum.net.cn/en/medical-informatics/fhir#resolve-references).

## Do four citations support both claims in a summary?

Use [eight fictional events](labs/claim-evidence/README.en.md) to check a correction and its acknowledgement, then trace a signing event to the right note.

## Which report version did the summary cite?

Save [report_versions.py](report_versions.py) and the [four synthetic rows](report-version-lab.csv) in the same directory. Run `python3 report_versions.py` with Python 3.8 or newer. Check the version supplied to the model before comparing the citation. Matching versions still require a content review.

`match → stale-input → check-citation → match`

[Try the exercise before reading the answers](https://beta.miforum.net.cn/en/medical-ai#version-check) · [Follow a report through seven hospital workflows](https://beta.miforum.net.cn/en/medical-informatics#case-route)

## How can 90% of AI summaries pass if only 30% of amended reports pass?

Check the citation in case 94 of [100 synthetic reports](labs/summary-evaluation/README.en.md). Use a spreadsheet or Python to calculate both group rates and see why excluding abstentions changes 3/10 to 3/8.

## Three documents were signed. How many can you open?

Compare [six synthetic archive manifests](labs/archive-manifest/README.en.md) in a spreadsheet or Python. Count entries, matching versions and readable versions to spot a stale copy, a duplicate and a file that fails to open.

Compare [30 attachments](labs/attachment-match/README.en.md) with the source inventory. Which two files can trade places without changing either byte count?

## The tests passed. What can the next shift trust?

Follow one equipment inspection form through [three handoff exercises](labs/software-factory/README.en.md). Try exporting the same record you just created and decide what to check next.

## From a shared translation to these exercises

Members of the Medical Informatics Forum (MiForum) once worked together to translate HL7. Zhu Ruohua and Li Ming describe that collaboration in [Ten Years of MiForum](https://beta.miforum.net.cn/about/ten-years#hl7) (in Chinese). The forum used `bbs.miforum.net.cn`. Today the same community, known as 蜜蜂会 (蜜蜂會), publishes the guides for these exercises on the [MiForum website](https://beta.miforum.net.cn/en/). [Read the community history](https://beta.miforum.net.cn/en/medical-informatics/miforum-history#forum-today).
