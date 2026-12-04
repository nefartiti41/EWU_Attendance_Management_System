# Two-minute project demo

This is a recording plan and live-demo guide. A recorded video is not included yet.

| Time | Show | Suggested narration |
| --- | --- | --- |
| 0:00–0:15 | Home and dashboard | “This Oracle APEX project keeps university course attendance in one place.” |
| 0:15–0:30 | Course form | “Courses support fractional credits, such as 4.5 for Database Systems.” |
| 0:30–0:45 | Enrollment and class session | “Students join a section. A dated session prepares attendance for eligible students.” |
| 0:45–1:10 | Mark Attendance | “We choose one class session, then click Present, Absent or Late for each student. Reason saves automatically.” |
| 1:10–1:30 | Summary and alerts | “Reports calculate attendance from eligible sessions. Our demonstration thresholds identify low attendance.” |
| 1:30–1:45 | Audit report | “A status change records its old value, new value, user and time.” |
| 1:45–2:00 | ER diagram and repository | “Nine related tables support the workflow. The repository includes SQL, diagrams, documentation and test evidence.” |

## Before recording
Use fictional demonstration data, hide account details and browser notifications, and restore temporary attendance changes afterward. Record the actual working application. Do not present saved screenshots as a live recording.

## Architecture
```mermaid
flowchart TD
    A["APEX forms and session roster"] --> B["Database API and SQL"]
    B --> C["Tables and constraints"]
    C --> D["Triggers and status audit"]
    C --> E["Reporting views"]
    E --> F["Summary, alerts and dashboard"]
```

## Challenges and solutions
- **Duplicate attendance:** a unique student/session pair prevents two records for the same class.
- **Attendance eligibility:** a database guard checks enrollment and session date.
- **Automatic class rosters:** a compound trigger inserts dependent attendance rows after the session statement completes, avoiding the earlier mutating-table problem.
- **Accurate percentages:** eligible sessions form the denominator; no-session cases return NULL.
- **Status accountability:** the audit trigger records status changes. Reason-only changes do not generate a status-change audit row.
- **Conflicting edits:** the saved roster API compares the original status and Reason before saving. This is a concurrency safeguard, not a claim of comprehensive multiuser testing.
