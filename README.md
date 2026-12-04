# EWU Attendance Management System

An Oracle APEX and Oracle Database course project for CSE302, East West University. It manages students, faculty, courses, sections, enrollments, class sessions and daily attendance.

![Attendance dashboard](docs/screenshots/Dashboard_Status_Courses.png)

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

The saved package is dated 10 November 2026. Its captured evidence covers status/Reason persistence, enrollment rules, duplicate rejection, auditing, roster creation and fractional credits. Tests were not rerun against Oracle during this GitHub packaging session. The consolidated installer was not independently rerun on a second empty schema.

Later requested UI refinements, including replacement filters and chart colors, may not be represented in this snapshot. Historical screenshots and test logs describe the version they captured. Faculty-specific authorization is future work in the saved package; authentication alone does not establish role isolation.

Demonstration people and attendance are fictional. Do not publish real attendance records or credentials. No login password is included. Historical project notes are retained in [docs/README.md](docs/README.md).
