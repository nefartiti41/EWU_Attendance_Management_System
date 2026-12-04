# Installation and APEX import guide

## What is available
This snapshot includes Oracle database DDL, fictional sample data, APEX UI components, configuration notes and historical test evidence. A complete APEX application export is not yet available. Database setup alone does not recreate the application's pages.

## 1. Prepare an empty schema
Use an Oracle APEX workspace with access to SQL Workshop. Create or choose a separate empty parsing schema. Keep the existing deployed application schema unchanged.

## 2. Choose one database creation script
- **With demonstration data:** upload `database/EWU_Install.sql` in SQL Workshop → SQL Scripts and run it.
- **Objects only:** use `database/EWU_Database_Schema.sql` instead.
- Do not execute both in the same schema. Existing-schema upgrades are separate scripts and should be reviewed before use.
- Review the execution report. The consolidated installer has not been independently rerun on a second empty schema.

## 3. Verify the database
Run this read-only check:

```sql
SELECT object_name, object_type, status
FROM user_objects
WHERE object_name LIKE 'EWU_%' AND status <> 'VALID';
```

Expected: no invalid project objects. Review the tables, views, triggers and roster API in Object Browser. Use `database/SQL_Query_Guide.sql` for readable demonstration queries.

## 4. Recreate the saved UI components
Follow [roster configuration](../apex/APEX_Roster_Configuration.md) and [credit configuration](../apex/APEX_Credit_Configuration.md). The HTML sources live in `apex/`. The roster requires its database API and APEX AJAX callback; opening the HTML alone does not provide a working application.

![Course form](screenshots/Course_Form.png)

![Session roster](screenshots/Session_Roster.png)

## 5. Import a full application when its export is available
1. Obtain the latest application export from its owner through APEX App Builder.
2. Review it before storing it under `apex/export/`; exclude credentials and real attendance data.
3. In the destination workspace, use App Builder's Import flow to upload the export.
4. Choose the intended parsing schema and resolve application-ID conflicts in the import wizard.
5. Check authentication, static files, external image dependencies and all page processes.
6. Run the acceptance checklist below before treating the installation as complete.

Menu wording can differ across APEX versions. This is an intended import workflow, not evidence that a fresh full import has already passed.

## Acceptance checklist
- [ ] Sign-in and sign-out work.
- [ ] Student, faculty, course, section and enrollment forms save correctly.
- [ ] Fractional credits persist after reopening a course.
- [ ] A new class session receives one roster entry per eligible student.
- [ ] Each status button changes only the selected student/session.
- [ ] Reason persists after reload.
- [ ] Summary, dashboard and alerts reflect the new status.
- [ ] Invalid enrollment and duplicate attendance are rejected.
- [ ] Status changes appear in the audit report.
- [ ] Filters and report downloads work.
- [ ] Authorization is reviewed separately from authentication.

## Demo data and historical tests
Seed people and attendance are fictional. Rollback-protected tests assume the original demo IDs and dates; inspect them before running against a modified dataset. See [test cases](TEST_CASES.md) for the scope and evidence.
