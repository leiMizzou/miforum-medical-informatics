# After a failed cutover, can a net gain of six hide a missing edit?

[简体中文](README.md) · [繁體中文](README.zh-Hant.md)

A hospital tried a new system for 40 minutes and rolled back. The trial produced 13 events. Eight additions and two cancellations yield six more active records. The three edits change the contents without changing the count. An edit can fail and leave that total intact.

Download the repository. From its root, run these commands with Python 3.8 or later. The script reads only the fictional data provided here. It needs no network access or third-party packages. Keep real data out of this exercise.

```sh
cd labs/rollback-reconcile
python3 reconcile.py
python3 -m unittest -v
```

```text
net: expected +6, simulated +6
applied: 12/13
unresolved: E10
```

## Find the conflict

Open [example.csv](example.csv). Each line lists the event, action, record, required prior version, intended version and snapshot version. A dash means the record is absent. Each record has one independent event.

1. Find `E10,edit,D10,v1,v2,v0`. The edit requires v1 before moving to v2. The snapshot has v0. The simulation flags the conflict and skips that edit.
2. The other two edits, eight additions and two cancellations succeed. All 13 events have outcomes. Only 12 succeeded.
3. In a copy, change the last field of E10 to v1 and rerun only `python3 reconcile.py`. All 13 succeed. The net gain is still six.
4. Restore the copy, then omit E10 entirely. Now 12/12 appear to succeed with the same net gain. Compare the result with an independent list of all 13 event IDs to detect the omission.

The [six tests](test_reconcile.py) assume the original fixture. The simulation checks version preconditions for independent events. Real recovery and dependencies across records are outside its scope.

[Worked example and calculation](https://beta.miforum.net.cn/en/medical-informatics/knowledge/labs/rollback-reconcile#replay) · [Background on migration checks](https://beta.miforum.net.cn/en/articles/post_326e4f2474e141e2a2b4ebadaff333a2) · [Attachment versions](../../cases/data-portability.md)
