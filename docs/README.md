# EWU Attendance Management System

CSE302 - Database Systems, Fall 2026. Instructor: Sanzana Karim Lora.

## Installed application

- Workspace: NEFA
- Application ID: 25777
- Application: https://oracleapex.com/ords/r/nefa/ewu-attendance-management-system/
- Sign in with an existing Oracle APEX workspace account.
- The application is already installed; do not run the installation SQL against the current schema.

## Files

- EWU_Project_Report.pdf: design, ER model, normalization, features, queries, observed test results, and remaining acceptance checks.
- EWU_Install.sql: consolidated source for an empty schema. Creates tables, constraints, triggers, sample data, and reporting views. This consolidated installer has not been separately rerun on a second empty schema; its component statements and corrected seed script were executed in NEFA.
- EWU_Queries_and_Tests.sql: eleven query problems, integrity counts, invalid-object check, and five rollback-protected validation tests.
- EWU_Test_Results.txt: captured results from SQL Workshop.
- Session_Roster.png: authenticated runtime roster evidence.
- build_report.py: editable ReportLab source for the report.

## Usage

1. Register students and maintain faculty, courses, and sections.
2. Enroll students before creating class sessions.
3. Create a session: the database inserts default Absent attendance records for enrolled students.
4. Open Mark Attendance, choose a course and class date/session, and click Present, Absent or Late for each student. Reason saves automatically.
5. Inspect Attendance Summary, Low Attendance Alerts, Attendance Sheet, Attendance Audit, and Dashboard.

Attendance percentage counts Present and Late, uses all eligible sessions as the denominator, and considers only eligible sessions through today. Alerts start below 75%; Critical is below 60%. These are demo rules, not an assertion of official EWU policy.

## Verified results

30 students, 45 enrollments, 40 sessions, 450 attendance records. Query/test script: 14 statements successful, zero errors. Five integrity tests passed: duplicate blocked; non-enrolled student blocked; invalid status blocked; status change audited; session generated 12 Absent rows. All validation mutations rolled back. No invalid EWU database objects.

## Interface and final integrity improvements

Home has a responsive campus-photo welcome panel, four quick actions, and short workflow guidance. Login uses matching blue-and-white styling. Session Type is a Lecture/Lab dropdown; Attendance Status has three valid options. New eligible enrollments backfill existing session rosters. History guards block changes to session date/section, enrollment identity/date, and attendance identity once records exist. Status and remarks remain editable.

Four additional checks passed with zero script errors and all test changes rolled back. See EWU_Final_Enhancements.sql and EWU_Final_Test_Results.txt. The updated empty-schema installer includes these triggers. Do not rerun the installer in NEFA.

EWU_ER_Diagram.pdf, .png, .svg and .dot provide the detailed physical ER diagram with primary keys, foreign keys, unique keys and cardinalities. build_er.py regenerates it.

## Remaining acceptance work

The running application opens a separate APEX login. A live student Department filter passed (30 records reduced to the expected 6, then reset). The runtime session subsequently expired; remaining UI checks require sign-in. Check create/edit forms, report filters/downloads, and chart rendering. The report includes Taskina Islam Titi (2024-3-60-644), Afia Shahana Chowdhury (2024-1-60-069), and Masuma Akter (2024-3-60-529). The application export could not be retrieved: download waits timed out and a direct Export action displayed Chrome ERR_BLOCKED_BY_CLIENT. The package does not contain an APEX application export. Export from App Builder manually when available; the app itself remains saved in NEFA.

Faculty/student-specific role restrictions are future work; authentication is enabled.

## University details update - 9 November 2026

Official course source: https://fse.ewubd.edu/computer-science-engineering/undergraduate-programs

| Code | Course | Total credits |
| --- | --- | --- |
| CSE207 | Data Structures | 4 |
| CSE209 | Electrical Circuits | 4 |
| CSE302 | Database Systems | 4.5 |
| CSE325 | Operating Systems | 4 |

The course correction script ran in NEFA: 6 statements successful, 0 errors. Sample faculty, students, assignments and attendance remain fictional. Team members are report authors, not invented attendance subjects.

Two database email triggers enforce @std.ewubd.edu for students and @ewubd.edu for faculty, after trimming and lowercasing. Both rejection tests passed; demo addresses are examples, not verified mailboxes. There are now nine triggers and eleven tested integrity scenarios.

The campus hero uses the supplied photo's matching source URL at https://en-cdn.banglanews24.com/public/news_images/2024/05/20/1716218831.East%20West%20University%202.jpg . It currently depends on that external image host.

Historical captured SQL results retain the course codes used at the time of the original tests; the installer, current database and query portfolio use the corrected official codes.

## Fractional credit fix

Course form and report use decimal number formatting. Runtime test passed: CSE302 was saved as 4.5, the report displayed the fraction, and reopening the edit form returned 4.5. Database credit is NUMBER(3,1), supporting one decimal place.

## Daily session roster update

Mark Attendance now selects one course and class date/session before showing each enrolled student once. Click Present, Absent or Late to save one row immediately. Reason saves when leaving the field or pressing Enter. Student ID/name search and status filters are included.

The old status has been removed from active records, dropdowns, filters and calculations. Existing records using it became Absent; prior reason text was preserved, otherwise a migration explanation was added. Raw audit history is preserved; unsupported historical values display as Legacy status. The old all-session marking report is disabled.

Attendance percentage now counts Present + Late over all eligible sessions. The compatibility view field excused_count remains zero and is hidden in the interface. Internal REMARKS storage is labeled Reason in user-facing forms and reports.

EWU_Session_Roster_Update.sql upgrades the existing schema; EWU_Session_Roster.html and APEX_Roster_Configuration.md document the deployed page and Ajax callback. The updated empty-schema installer includes the API procedure and the three-status constraint.

Verified: 12 distinct students for one CSE302 session; all three status buttons; Reason save/reload; date filter; student search; status filter; removed-status rejection; all three supported statuses accepted; no unsupported active status; new percentage denominator. Database upgrade: 8/8 statements, zero errors. Validation: 5/5 statements, zero errors; four tests passed with rollback. No invalid EWU database objects. UI test row restored.

## Schema and report submission documents - 10 November 2026

EWU_Detailed_Schema.pdf provides all columns, Oracle types, nullability, defaults, PK/FK/UNIQUE/CHECK rules, cardinalities, normalization, trigger/view/API descriptions and DDL. EWU_Database_Schema.sql creates objects only in a new schema. The 10-page report includes live course-form, attendance roster/summary and four dashboard charts. Three supplied team members are included; remaining acceptance limits are stated explicitly.
