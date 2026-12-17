# The tests passed. What can the next shift trust?

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [Python exercise](acceptance_lab.py)

Give two people a fictional equipment inspection form. One changes the form. The other gets only the evidence left behind the next morning. Make a prediction for each exercise, then run `python3 acceptance_lab.py` from this directory. Python 3.8 or later is enough. The script works offline with the standard library.

## 01/03　Follow one value through an export

The new form writes and reads `location`. The exporter still reads `place`. The form test creates a fresh record. The export test uses an old fixture. Both recover 南楼 (“South Building”). What happens when the exporter gets the new record and the form opens the old one?

The last two values on the first line are empty strings. Change the export test to consume the record just created by the form and check the actual cell. A file with the correct row count can still lose a building.

The second line explores one migration rule. Suppose the two fields mean exactly the same thing. Conflicting values or two missing fields trigger `review`. Add a record where both fields say 南楼. What should the reader return?

[Further reading on integration tests in a lights-out software factory](https://beta.miforum.net.cn/en/articles/post_1bbc94d292374639813239a966db2ed7)

## 02/03　Make the old version fail first

For this exercise a label may contain up to two Unicode code points after NFC normalization. Add 甲𠮷 and `e\u0301乙` to the three basic cases. The second string starts with an e followed by a combining acute accent. Counting raw UTF-16 code units rejects both additions.

The lists in the output name the mismatches. The old implementation goes from 3/3 to 3/5. Its replacement passes the same five cases. Now change `candidate` to count code points in the raw string. Which failure survives? The length rule belongs to this puzzle. A name field needs its own requirements.

[Further reading on evidence for an agent harness](https://beta.miforum.net.cn/en/articles/post_099317f9f88b4eedbb1f6f528e07a3bb) · [Unicode normalization](https://www.unicode.org/reports/tr15/)

## 03/03　The save acknowledgement never arrived

Assume a unique operation ID for each write. The script tries four readbacks. No result and a previous write to the same record both leave the outcome unknown. A matching operation with a different location calls for review. A match on every field lets the next shift check reopening and export. The script never retries a write.

Hand your partner the operation ID, the expected values and the last observation. Can they tell you what evidence is missing? The lookup can run inside one session. The decision to require that lookup because of an earlier session crosses the boundary between runs.

[Further reading on a factory harness and handoffs](https://beta.miforum.net.cn/en/articles/post_e36f0ef2cd4842b1829621e5b5bc64ad) · [Terminology from the arXiv preprint](https://arxiv.org/html/2611.06946v1)

This AI-assisted exercise accompanies a MiForum series. All records are fictional. The five test inputs were written for this lesson. They provide no measurements of the paper’s experiment, hospital operations or production reliability.
