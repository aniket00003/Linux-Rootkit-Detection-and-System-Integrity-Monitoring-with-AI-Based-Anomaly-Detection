# 10 · Evaluation plan

The following 18 cases specify expected behaviour. All are pending on the two target guests. The 16 December local file exercise on Debian is separate evidence for part of M03. They must be run and recorded before they can support a performance claim.

| Case | Check | Input and ground truth | Expected status |
|---|---|---|---|
| T01 | M01 | Matching process identities in comparable scope | MATCH |
| T02 | M01 | Confirmed ordinary exit between snapshots | EXPLAINED |
| T03 | M01 | Synthetic persistent missing record with comparable observations | REVIEW |
| T04 | M01 | Different PID namespaces, no agreed mapping | UNKNOWN |
| T05 | M02 | Matching synthetic maps in reordered rows | MATCH |
| T06 | M02 | One synthetic entry differs from a comparable baseline | REVIEW |
| T07 | M03 | Altered copy of a disposable monitored file | REVIEW |
| T08 | M03 | Unchanged disposable file and trusted reference | MATCH |
| T09 | M03 | Monitored file absent, readable parent and confirmed earlier presence | REVIEW |
| T10 | M03 | Reference missing or of unverified provenance | UNKNOWN |
| T11 | M03 | Authorized version change with verified replacement reference | EXPLAINED |
| T12 | M04 | Known inventory and compatible profile | MATCH |
| T13 | M04 | New synthetic module without an explanation | REVIEW |
| T14 | M04 | Documented hardware-related module addition | EXPLAINED |
| T15 | M04 | Signature text present but validation evidence missing | UNKNOWN for validation |
| T16 | M02 | Confirmed inapplicable dispatch check on a specific build | UNSUPPORTED |
| T17 | M02 | Approved measurement would apply but required evidence is missing | UNKNOWN |
| T18 | Integration | Simulated collector failure in one module | ERROR for that module, other results retained |

## How to run a fair comparison

1. Freeze inputs and expected answers separately. Assign one ground-truth label per case. Use an independent reviewer to check them.
2. Run the same case set under each relevant build. Keep measured, historical and simulated records separate. Record any missing data.
3. Score one decision per declared subject and test case. For anomaly scoring use REVIEW as positive, MATCH or EXPLAINED as negative. Evaluate all other outcomes separately as coverage or handling failures. Report a positive case that lacks a verdict explicitly.
4. Record CPU or elapsed time, peak memory if measured, repetitions and method. Report counts per OS and module, especially with small samples. Do not mix expected outcomes with measured results.
5. Evaluate error handling against the expected non-verdict statuses. Report attempted, completed, unknown, unsupported and errored checks together. A low false-positive rate can be misleading when coverage is poor.

## Worked arithmetic, fictional data

Suppose 12 comparable test cases produce 3 true positives, 6 true negatives, 1 false positive and 2 false negatives. Three other attempted checks lacked a verdict. [S24]

| Metric | Formula | Fictional value |
|---|---|---|
| Accuracy | (TP + TN) / (TP + TN + FP + FN) | 9/12 = 75% |
| Precision | TP / (TP + FP) | 3/4 = 75% |
| Recall | TP / (TP + FN) | 3/5 = 60% |
| F1 | 2TP / (2TP + FP + FN) | 6/9 ≈ 66.7% |
| False-positive rate | FP / (FP + TN) | 1/7 ≈ 14.3% |
| Coverage | Completed comparisons / attempted comparisons | 12/15 = 80% |

Use N/A when a denominator is zero. The figures above illustrate calculation only. A result on synthetic cases describes the test set and cannot establish a live rootkit detection rate.

**Run record.** Save case ID, date/time, build, evidence origin, ground truth, input version, observed status, reason, run time, reviewer and artifact reference. Keep a separate row for each rerun.
