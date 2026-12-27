# Three documents were signed. How many can you open?

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md)

**Which manifest matches every signed version but lets you open only two?** Suppose the signed list is A1, B1 and C2. Letters identify documents. Numbers identify versions. One team sent A1 twice. Another submitted C1. Counting rows misses both errors.

## Check the data in a spreadsheet

Group the [18 synthetic rows](manifest.csv) by `scenario`. Count the rows in each group. Match the `document` and `version` columns together against the signed list. Count each signed version once at most. Repeat the match using only rows with `readable` set to 1. One copy that opens is enough for a version to count as readable.

| Scenario | Rows | Matched | Readable | Interpretation |
| --- | ---: | ---: | ---: | --- |
| missing | 2 | 2/3 | 2/3 | C2 is absent. |
| old | 3 | 2/3 | 2/3 | C1 cannot stand in for C2. |
| duplicate | 3 | 2/3 | 2/3 | A1 appears twice and C2 is missing. |
| unreadable | 3 | 3/3 | 2/3 | C2 is listed but fails to open. |
| complete | 3 | 3/3 | 3/3 | All three signed versions open. |
| retained | 4 | 3/3 | 3/3 | An older copy, C1, is still present. |

## Reproduce with Python

Save the [script](archive_manifest.py), [data](manifest.csv) and [tests](test_archive_manifest.py) together. Use Python 3.8 or later. No packages or network access are needed.

```sh
python3 archive_manifest.py
python3 -m unittest -v test_archive_manifest
```

The `missing` column lists absent signed versions. The `unavailable` column lists matching versions that failed to open. To check one case, pass the path to the CSV downloaded from the guide after the script name. Try adding `unreadable,C,2,1` to the unreadable group. You now have four rows, three matches and three readable versions.

The example simulates readability with a flag. It never opens real health records or assesses content, signature validity or regulatory compliance.

[MiForum medical informatics guide to archived records](https://beta.miforum.net.cn/en/medical-informatics/knowledge/record-archive#evidence)
