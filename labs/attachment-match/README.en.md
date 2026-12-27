# All 30 attachments open. Which two are linked to the wrong records?

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

In the last column of the receiving log, all 30 files contain data and every byte count matches. **Only 28 files belong to the records they are linked to.** Find the two exceptions, then compare your results with [the original MiForum exercise](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/missing-attachment#replay).

## Check by record and attachment

The [source manifest](manifest.csv) lists 30 record and attachment pairs. The [receiving log](observed.csv) gives the contents at three stages. Each short string stands for a complete fictional file. A dash means the file is missing. A blank cell represents an existing file with zero bytes.

1. Join the two tables on both `record` and `attachment`. Count the manifest rows first. Even if a log row disappears, the denominator stays at 30.
2. For each stage, count nonempty files, count matching UTF-8 byte lengths, then compare the contents with the source for each pair.
3. Look at R08 and R19. Comparing just the two sets of file contents would also miss the swap.

| Record / attachment | Source | Received | Repaired | Swapped |
| --- | --- | --- | --- | --- |
| R08 / A08 | DOC-08 | Missing | DOC-08 | DOC-19 |
| R19 / A19 | DOC-19 | Empty | DOC-19 | DOC-08 |

Both strings occupy six bytes. Initially 28/30 files have content, and those same 28 match their records. After the swap, all 30 have content and just 28/30 match their records.

## Reproduce the counts offline

Save both CSV files, [the checker](attachments.py) and [nine tests](test_attachments.py) in one folder. Run with Python 3.8 or later. Only the standard library is required.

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

Try removing R08 from the receiving log. The repaired column will yield 29/30 and the checker will identify the missing pair. Duplicate keys and unexpected pairs raise an error.

[HL7 FHIR R4 Attachment.size](https://hl7.org/fhir/R4/datatypes-definitions.html#Attachment.size) describes the file size in bytes. The data, stages and scoring rules here belong to this teaching example. The comparison depends on a reliable source manifest. It does not test page rendering, page counts or clinical content.
