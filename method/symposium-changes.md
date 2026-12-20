# What changed in Symposium, 20 March to 19 December 2026

Each change is dated by **the first public record that shows it**. Anyone can find that record in the public index. The research desk found each one with its own scripts on 19 December 2026. In every case, no record in the index began between the last record without the change and the first record with it. So each date is exact to the record. Times are UTC.

What each change did is the lab's word, from its private code, except where a record field is named.

| First record that shows it began | What changed | Where a record shows it |
|---|---|---|
| 20 Mar 2026, 22:12 | The first public record. Two debating models, an auditing model, a narrator, a rule-based signal program (version 1). Record format 1.3.0. | Every field of the earliest records |
| 15 Apr, 16:09 | Each turn records which model the provider says answered, and how many attempts it took. Three more debating models, the first two in this same record. | `/transcript/*/modelVersion`, `/transcript/*/attempts`, `/instrumentVersion/dialogue/models` |
| 16 Apr, 22:45 | Records stop naming the code version that made them. This lasts until 14 Sep. | `/instrumentVersion/codeCommit` is empty |
| Between 23 and 26 Apr | Outside the lab: a provider pointed one debater's name at a newer model. The lab's code did not change. | `/transcript/*/modelVersion` differs from the name sent |
| 14 Sep to 2 Oct | No records. | The index has none that began in that time |
| 2 Oct, 15:49 | Every seat names a fixed model. The auditor is chosen from three, and a record says which. Records name their code version again. New debating models. | `/instrumentVersion/auditor/key`, `/instrumentVersion/auditor/familyGuard`, `/metadata/auditor`, `/instrumentVersion/codeCommit` |
| 10 Oct, 03:12 | A missing reading is no longer filled with a stock value: the gap is left and marked. Signal program version 2. The record states the turn prompt's fingerprint, the token policy and the audit schedule. Each audit records which model answered. | `/auditor/auditLog/*/incomplete`, `/defaultedFields`, `/truncated`; `/instrumentVersion/heuristics`; `/instrumentVersion/dialogue/conditions`; `/auditor/auditLog/*/servedModelId` |
| 11 Oct, 15:01 | A final audit after a run reaches its turn limit. One starting length cap of 250 for every debater. The flag `fabricationRisk` becomes `verificationNeeded`. The record says who opened. | `/diagnostics/finalAudit`, `/auditor/auditLog/*/terminal`, `/transcript/*/tokenLimit`, `/auditor/auditLog/*/flags`, `/metadata/opener` |
| 24 Nov, 15:39 (no outside timestamp yet: see below) | Record format 1.4.0, with a contract version. Symposium did not change with it. | `/schemaVersion`, `/contractVersion` |

**Since 11 October Symposium has not changed** (the lab's word). The records agree as far as they can show: every sampled record from 11 Oct to 24 Nov resolves to one snapshot in the public checker's list. See "Which version of Symposium made a record" in [`symposium.md`](symposium.md).

**Every date here is the lab's own.** An outside authority's timestamps show that the index's daily files through 14 Oct existed by 14 Oct 2026, and the file for 20 Oct by 2 Nov 2026. For the 91 records filed after that, on 24 Nov, 17 Dec and 18 Dec, nothing outside the lab yet shows when they existed; the last row is one of them. [`versions.md`](versions.md) lists the timestamps.

**What this list leaves out.**

- The day each change was written, and the times the lab's service was updated. Both rest on the lab's private history.
- Changes to how records are stored and indexed. They change nothing a record says.

**Not established.**

- Why steering began later in the April runs than in October's.
- Which model answered as auditor before 10 Oct.
