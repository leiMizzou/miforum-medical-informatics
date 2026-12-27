# The AI assistant says “booked”. Which record confirms it?

[简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [Original article](https://beta.miforum.net.cn/en/articles/post_dbad65cdaddc40c183dc7970662562c6)

Two users saw the same timeout. Only one has a confirmed appointment. How would you test a healthcare assistant that also sends reminders?

Open the [14 synthetic rows](snapshots.csv) before reading the answers. Cases C and D timed out. Case E got an old reminder after cancellation. What can each person safely be told in this simulation?

## Work it out

Each `case` is one booking attempt. The screen shows a `signal` and the user chose a `requested_site`. The last four fields come back from the appointment system. They identify an appointment, a site, a revision and a status. Four blanks mean no record came back.

1. Group by attempt and remove exact repeats. A slot display tells you only that a slot was visible. A timeout without a record leaves the outcome unknown.
2. Flag multiple appointment IDs for review. Compare numeric revisions only within one appointment. If two distinct records tie for the newest revision, flag the case for review.
3. Check the site on the most recent record. Flag a mismatch for review. For a matching site, read `pending`, `booked` or `cancelled` from that record.

|Case|Evidence|Result|
|---|---|---|
|A|Only a slot was displayed|Slot only|
|B|Request ID issued, acceptance pending|Pending|
|C|Timeout and no record|Unknown|
|D|Timeout, then a confirmed record at South in revision 2|Confirmed|
|E|North cancelled in revision 2. A confirmation from revision 1 came later.|Cancelled|
|F|North requested, South confirmed|Review|
|G|The same confirmation arrived twice|Confirmed once|
|H|Two different states in revision 2 of one appointment|Review|
|I|Two appointment IDs for one attempt|Review|

Only D and G can be confirmed, or 2/9 attempts. Another 3/9 need review. Counting rows would count G twice and include the stale confirmation for E. These fractions describe this example alone.

## Reverse the arrival order

Download this folder. From inside it, run the [checker](appointment_check.py) and [tests](test_appointment_check.py) with Python 3.8 or later. The standard library is sufficient.

```sh
python3 appointment_check.py
python3 appointment_check.py --case E --reverse
python3 -m unittest -q
```

The second command should print `E  cancelled`. Change the returned site for F from `south` to `north`. The confirmed count should increase from two to three. Restore the example before rerunning the tests.

## Scope and further reading

All records are fictional. The script reads the included file offline. It cannot contact a hospital or book an appointment. Keep real patient data out of this exercise.

The three status terms follow the [HL7 FHIR R4 appointment status code system](https://hl7.org/fhir/R4/codesystem-appointmentstatus.html). The CSV format, numeric revisions and review rules belong to this exercise. Never assume that version identifiers in another system sort numerically.

Read about [verifying bookings](https://beta.miforum.net.cn/en/topics/medical-agents), [hospital information system integration](https://beta.miforum.net.cn/en/medical-informatics/knowledge/his-integration) or [medical AI in practice](https://beta.miforum.net.cn/en/medical-ai).
