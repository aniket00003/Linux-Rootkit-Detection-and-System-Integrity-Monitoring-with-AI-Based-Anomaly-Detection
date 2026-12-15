# 05 · How evidence moves through RootGuard

**Design draft.** The team can implement and test each comparison using small labelled records before the target machines are ready.

## Boundaries

1. The profiler records the OS, kernel build, architecture, time, boot scope and supported checks.
2. Read-only collectors provide observations. A separate importer accepts synthetic records. Mark the origin at input and keep it through export.
3. A baseline store supplies approved references and their version. A mismatch in scope or build prevents the affected comparison.
4. Four independent pieces of analysis return the same result format. Some share underlying Linux interfaces, which limits corroboration.
5. The coordinator keeps the reasons, groups related observations and reports coverage. A module error leaves the other results intact.
6. SQLite stores the history. The CLI and later dashboard display the same records. The dashboard should only read approved report data.

## Proposed result format

Each check returns one record per subject. The following example is fictional.

```json
{
  "schema_version": 1,
  "run_id": "demo-001",
  "case_id": "T07",
  "module": "M03",
  "origin": "synthetic",
  "profile_id": "example-only",
  "reference_id": "sample-v1",
  "subject": "lab/sample-B.txt",
  "status": "REVIEW",
  "reason": "digest_changed",
  "comparison_completed": true,
  "evidence": ["expected and observed digests differ"],
  "limitation": "Authorization is unknown",
  "next_action": "Check the approved change record"
}
```

Measured runs also need UTC start and end times, a build label, an artifact reference, an operator or run ID and reproducible test conditions. Store only the minimum data needed for review. Conditions such as permission denial belong in the evidence field.

| Status | When to use | Counts as comparison completed? |
|---|---|---|
| MATCH | Compared the declared objects and found agreement | Yes |
| EXPLAINED | Evidence accounts for a benign change | Yes |
| REVIEW | A comparable observation differs without an accepted explanation | Yes |
| UNKNOWN | A required observation or trusted reference is missing | No |
| UNSUPPORTED | This build lacks a suitable check or the proposed check is inapplicable | No |
| ERROR | The collector or comparison failed unexpectedly | No |

**Confidence and impact are separate.** A confirmed change to a critical executable can have high potential impact while the cause remains unknown. Show a short reason for any reported priority. Never turn a count of anomalies into a probability of compromise.

## Integration agreement

Use one run record, many per-subject findings and separately versioned baseline records. Keep case labels outside the input consumed by the detector. A reviewer should be able to reproduce the scenario without seeing the expected answer. Keep test runs distinguishable from live results in storage, CLI output, exports and screenshots.

Keep the plain-language summary specific. For example, “Three of four checks completed. The binary matched. M02 lacked an approved measurement. One module change needs review.”
