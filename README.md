# EWU Attendance Management System

An Oracle APEX and Oracle Database course project for CSE302, East West University. It manages students, faculty, courses, sections, enrollments, class sessions and daily attendance.

## Explore the project

- [Installation and APEX import guide](docs/INSTALLATION.md)
- [15 documented test cases and evidence](docs/TEST_CASES.md)
- [Two-minute demo plan, architecture and challenges](docs/DEMO_WALKTHROUGH.md)
- [SQL query guide](database/SQL_Query_Guide.sql)
- [Updated 20-page project report with actual outputs and screenshots](docs/EWU_Project_Report.pdf)
- [Editable Word report](docs/EWU_Project_Report_20_Pages.docx) · [OpenDocument report](docs/EWU_Project_Report_20_Pages.odt)
- [Full SQL appendix](database/Appendix_A_Full_SQL.sql)
- [Executed report queries and rollback-protected trigger tests](database/EWU_Report_Queries_and_Trigger_Tests.sql)
- [Presentation slides](presentation/EWU_Attendance_Management_System.pptx)

**Stack:** Oracle APEX · Oracle Database · SQL · PL/SQL · HTML · CSS · JavaScript

## Features

- Mark one student in one class session as **Present**, **Absent** or **Late**, with automatic saving and an optional **Reason**.
- Maintain courses with fractional credits, including 4.5 credits.
- Create session rosters automatically from eligible enrollments.
- Prevent duplicate attendance and attendance for unenrolled students.
- Record status changes with old/new values, user and time.
- Review attendance summaries, sheets, dashboard charts and low-attendance alerts.
- Validate student email domains (`@std.ewubd.edu`) and faculty domains (`@ewubd.edu`).

## Team

| Member | Student ID |
| --- | --- |
| Taskina Islam Titi | 2024-3-60-644 |
| Afia Shahana Chowdhury | 2024-1-60-069 |
| Masuma Akter | 2024-3-60-529 |

## Repository guide

| Folder | Contents |
| --- | --- |
| [database](database/) | Installer, schema-only DDL, queries, validation scripts and upgrades |
| [apex](apex/) | Attendance roster HTML, home panel and APEX configuration notes |
| [docs](docs/) | Project report, detailed schema, ER diagrams, screenshots and historical test evidence |
| [presentation](presentation/) | Six-slide PowerPoint and complete group script |
| [tools](tools/) | Original diagram/report generation scripts |

## App screenshots

Screenshots from the saved application demonstration, using fictional sample data.

### Mark attendance
Select a class session and update each student's status and Reason.

![Mark attendance session roster](docs/screenshots/Session_Roster.png)

### Attendance summary
Review Present, Absent and Late totals and attendance percentages.

![Attendance summary report](docs/screenshots/Attendance_Summary.png)

### Course form
Maintain course details with fractional credit values.

![Course form with fractional credits](docs/screenshots/Course_Form.png)

### Dashboard: attendance and courses
View attendance status totals and course-level activity.

![Attendance status and course dashboard](docs/screenshots/Dashboard_Status_Courses.png)

### Dashboard: absence and risk
Review absence patterns and students needing attendance follow-up.

![Absence and attendance risk dashboard](docs/screenshots/Dashboard_Absence_Risk.png)

## Database design

Nine tables: Department, Student, Faculty, Course, Section, Enrollment, Class Session, Attendance and Attendance Audit. Enrollment resolves the student–section many-to-many relationship. A unique student/session pair prevents duplicate attendance.

![Database ER diagram](docs/er-diagram/EWU_ER_Diagram.png)

## Setup

1. Use a **new, empty Oracle schema** in an Oracle APEX workspace.
2. In **SQL Workshop → SQL Scripts**, upload and run [EWU_Install.sql](database/EWU_Install.sql). This creates database objects and fictional demonstration data. Do not run it against the existing project schema.
3. Alternatively, [EWU_Database_Schema.sql](database/EWU_Database_Schema.sql) creates objects without the demonstration seed. Do not run both creation scripts in the same schema.
4. Follow [APEX roster configuration](apex/APEX_Roster_Configuration.md) and [credit configuration](apex/APEX_Credit_Configuration.md) when recreating the interface.
5. Run the read-only queries in [EWU_Queries_and_Tests.sql](database/EWU_Queries_and_Tests.sql). Its final PL/SQL block also contains rollback-protected, demo-data-dependent validation tests; review it before execution.

**APEX export status:** this repository contains saved database and UI component sources, not a complete APEX App Builder application export. A full export is still needed to recreate every page automatically. Export the latest application from App Builder and add it under `apex/export/` when available.

## SQL query portfolio

[EWU_Queries_and_Tests.sql](database/EWU_Queries_and_Tests.sql) includes filtering, INNER/LEFT/RIGHT JOIN, GROUP BY, HAVING, subqueries, correlated subqueries, analytic ranking and integrity checks. [SQL_Query_Guide.sql](database/SQL_Query_Guide.sql) provides readable examples for revision and demonstration.

## Attendance rules

Attendance percentage = `100 × (Present + Late) / eligible sessions`. Sessions must be on or after enrollment and no later than today. With no eligible sessions, percentage is NULL. Warning is below 75%; Critical is below 60%. These thresholds are project rules, not a statement of official EWU policy.

The physical column `STUDENT_NO` is the displayed Student ID; internal `STUDENT_ID` is a numeric primary key. The physical `REMARKS` column is displayed as Reason. A legacy compatibility count remains zero and hidden in the saved interface.

## Verification and version limits

**4 December 2026 update:** the 20-page report includes ten current query output screenshots, student/faculty form email errors, audit and roster before/after results, eight database tests (six rejected violations), six entity forms, current reports/dashboard, eight genuine survey submissions, AI disclosure and the team-confirmed contribution statement. Test mutations were rolled back or rejected.

The current `Administration Rights` scheme returns `TRUE`, so faculty-specific role isolation is not implemented. Master counts remain below the revised minimum of ten for departments, faculty, courses and sections; future-date protection is partial. These gaps are disclosed in the report.

The saved package is dated 10 November 2026. Its captured evidence covers status/Reason persistence, enrollment rules, duplicate rejection, auditing, roster creation and fractional credits. The new report evidence was rerun against Oracle on 4 December 2026; historical logs retain the results of their earlier runs. The consolidated installer was not independently rerun on a second empty schema.

The current report captures the replacement course/section/room/session filters. Older standalone gallery images and source snapshots may not represent every later UI refinement or chart-color request. Historical screenshots and test logs describe the version they captured. Faculty-specific authorization is future work in the saved package; authentication alone does not establish role isolation.

Demonstration people and attendance are fictional. Do not publish real attendance records or credentials. No login password is included. Historical project notes are retained in [docs/README.md](docs/README.md).
