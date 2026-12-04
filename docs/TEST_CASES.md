# Test cases and evidence

These results summarize saved test evidence from November 2026. They were **not rerun during GitHub packaging**. “Historical pass” means the saved log reports the behavior; it is not a claim about a new installation.

| ID | Input or action | Expected result | Recorded result | Evidence |
| --- | --- | --- | --- | --- |
| T01 | Insert a duplicate student/session attendance pair | UNIQUE constraint rejects it | Historical pass | [Original results](test-results/EWU_Test_Results.txt) |
| T02 | Insert attendance for an unenrolled student | Enrollment guard rejects it | Historical pass | [Original results](test-results/EWU_Test_Results.txt) |
| T03 | Save an unsupported status | CHECK constraint rejects it | Historical pass | [Roster results](test-results/EWU_Roster_Test_Results.txt) |
| T04 | Change an attendance status | One audit row captures old/new status | Historical pass | [Original results](test-results/EWU_Test_Results.txt) |
| T05 | Create a session in demo section 1 | Generate 12 default Absent records | Historical pass | [Original results](test-results/EWU_Test_Results.txt) |
| T06 | Change a session date after attendance exists | History guard rejects it | Historical pass | [Final checks](test-results/EWU_Final_Test_Results.txt) |
| T07 | Change an enrollment date with attendance history | History guard rejects it | Historical pass | [Final checks](test-results/EWU_Final_Test_Results.txt) |
| T08 | Change an attendance record's student identity | Identity/enrollment guard rejects it | Historical pass | [Final checks](test-results/EWU_Final_Test_Results.txt) |
| T09 | Add eligible student 30 to demo section 1 | Backfill 10 existing session records | Historical pass | [Final checks](test-results/EWU_Final_Test_Results.txt) |
| T10 | Click Present, Absent and Late for demo student 001 | Only that row saves | Historical pass; row restored | [Roster results](test-results/EWU_Roster_Test_Results.txt) |
| T11 | Enter Reason, then reload the class | Reason persists | Historical pass; value restored | [Roster results](test-results/EWU_Roster_Test_Results.txt) |
| T12 | Select CSE302 and 1 October 2026 | Restrict session choices to matching classes | Historical pass | [Roster results](test-results/EWU_Roster_Test_Results.txt) |
| T13 | Calculate percentage | Present + Late divided by eligible sessions | Historical pass | [Roster results](test-results/EWU_Roster_Test_Results.txt) |
| T14 | Check project objects | No invalid EWU objects | Historical pass | [Final checks](test-results/EWU_Final_Test_Results.txt) |
| T15 | Save CSE302 credit as 4.5, reopen form | Fraction stays 4.5 | Historical pass | [Latest validation](test-results/EWU_Latest_Validation.txt) |

## Reproduction
Use [queries and tests](../database/EWU_Queries_and_Tests.sql), [roster validation](../database/EWU_Roster_Validation.sql) and the existing-schema enhancement scripts as appropriate. Read their assumptions first. Test-only mutations use savepoints and rollback; schema changes are not made reversible by those savepoints.

## Checks still required
Fresh empty-schema installation, full APEX import, all create/edit forms, report downloads, latest filter refinements, chart-color refinements and faculty-level authorization need current acceptance evidence. No load, penetration or comprehensive concurrency testing is claimed.
