from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, Preformatted, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('Helvetica','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('Helvetica-Bold','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
pdfmetrics.registerFont(TTFont('Courier','/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'))
P=Path(__file__).parent
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='Title2',fontName='Helvetica-Bold',fontSize=25,leading=31,textColor=colors.HexColor('#123d57'),spaceAfter=18))
styles.add(ParagraphStyle(name='Small2',fontSize=8,leading=11))
styles.add(ParagraphStyle(name='Code2',fontName='Courier',fontSize=6.7,leading=8,spaceAfter=5))
styles['Heading3'].fontSize=9
styles['Heading3'].leading=11
styles['Heading3'].spaceBefore=4
styles['Heading3'].spaceAfter=3
styles['BodyText'].fontSize=10
styles['BodyText'].leading=14
styles['Heading1'].textColor=colors.HexColor('#123d57')
story=[]
def p(t,style='BodyText'): story.append(Paragraph(t,styles[style]));story.append(Spacer(1,5))
def h(t): p(t,'Heading1')
def table(rows,widths=None):
    rows=[[Paragraph(escape(str(c)), ParagraphStyle('th',parent=styles['Small2'],textColor=colors.white,fontName='Helvetica-Bold') if i==0 else styles['Small2']) for c in r] for i,r in enumerate(rows)]
    t=Table(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#123d57')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#edf4f7'),colors.white]),('VALIGN',(0,0),(-1,-1),'TOP'),('BOTTOMPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),7),('LINEBELOW',(0,0),(-1,0),1,colors.HexColor('#123d57'))]))
    story.append(t);story.append(Spacer(1,12))
def new():story.append(PageBreak())

p('CSE302 | Database Systems | Fall 2026','Heading2')
p('EWU Attendance<br/>Management System','Title2')
p('Oracle APEX + Oracle Database','Heading2')
p('Implementation report and demonstration guide<br/>Updated on 10 November 2026')
table([['Project field','Value'],['Instructor','Sanzana Karim Lora'],['Workspace / Application','NEFA / App 25777'],['Platform','Oracle APEX 26.2.1'],['Team members and IDs','Taskina Islam Titi - 2024-3-60-644; Afia Shahana Chowdhury - 2024-1-60-069; Masuma Akter - 2024-3-60-529'],['Verification status','Database integrity and session roster UI checks passed. Remaining broader acceptance checks are documented.']], [130,380])
h('1. Introduction')
p('The application centralizes student registration, teaching assignments, section enrollment, class sessions, and attendance. Faculty can maintain records using APEX forms, inspect interactive reports, and identify enrollments that require attendance intervention.')
p('The scope follows the supplied CSE302 mini-project guidelines. The implementation includes nine normalized tables, three reporting views, nine triggers, six report/form pairs, one session roster with immediate saving and its edit form, four read-only attendance reports, a four-chart dashboard, and APEX account authentication. Sample people and email local parts are fictional. Student email must end with @std.ewubd.edu; faculty email must end with @ewubd.edu.')
table([['Sample data','Count'],['Departments / Faculty / Courses / Sections','3 / 3 / 4 / 4'],['Students','30'],['Enrollments','45'],['Class sessions','40'],['Attendance records','450']],[280,230])
p('Application: https://oracleapex.com/ords/r/nefa/ewu-attendance-management-system/','Small2')
new()
h('2. Database design and ER diagram')
p('A separate detailed physical ER diagram is also included as EWU_ER_Diagram.pdf, with keys, attributes and cardinalities. Each box represents a table. Lines connect parent and child tables. Each labeled relationship is one-to-many (1:M). Student and Section form a many-to-many relationship resolved by Enrollment.')
d=Drawing(510,420)
boxes={'Department':(170,360),'Student':(0,260),'Faculty':(340,260),'Course':(170,260),'Enrollment':(0,130),'Section':(260,160),'Class Session':(260,50),'Attendance':(0,20),'Attendance Audit':(0,-60)}
# Audit is shown separately below; keep the diagram on-page.
boxes.pop('Attendance Audit')
boxes={name:(x,y-50) for name,(x,y) in boxes.items()}
for name,(x,y) in boxes.items():
    d.add(Rect(x,y+65,150,40,fillColor=colors.HexColor('#edf4f7'),strokeColor=colors.HexColor('#123d57'),rx=5,ry=5))
    d.add(String(x+75,y+82,name,fontName='Helvetica-Bold',fontSize=10,textAnchor='middle',fillColor=colors.HexColor('#123d57')))
def edge(a,b):
    ax,ay=boxes[a];bx,by=boxes[b]; ax+=75;ay+=65;bx+=75;by+=105
    if ay<by:ay+=40;by-=40
    d.add(Line(ax,ay,bx,by,strokeColor=colors.HexColor('#5c7e91')))
    d.add(String((ax+bx)/2+4,(ay+by)/2,'1:M',fontSize=8))
for a,b in [('Department','Student'),('Department','Faculty'),('Faculty','Section'),('Course','Section'),('Student','Enrollment'),('Section','Class Session')]:edge(a,b)
for x1,y1,x2,y2 in [(260,195,150,165),(260,85,150,55),(0,295,-12,295),(-12,295,-12,55),(-12,55,0,55)]:
    d.add(Line(x1,y1,x2,y2,strokeColor=colors.HexColor('#5c7e91')))
for x,y in [(196,183),(196,73),(-9,235)]:d.add(String(x,y,'1:M',fontSize=8))
d.scale(0.9,0.9)
d.width=459
d.height=378
story.append(d)
p('Attendance Audit is an append-only status-change history generated by a trigger. It stores the attendance identifier as historical context, without a foreign key, so audit history can remain even if the source record is later removed.')
table([['Business rule','Implementation'],['One enrollment per student and section','UNIQUE(student_id, section_id)'],['One status per student and session','UNIQUE(session_id, student_id)'],['Distinct section in a semester','UNIQUE(course_id, section_no, semester)'],['Distinct session date and type per section','UNIQUE(section_id, session_date, session_type)']],[245,265])
new()
h('3. Table definitions and normalization')
p('The detailed column-level dictionary, keys, cardinalities and schema DDL are provided in the companion EWU_Detailed_Schema.pdf and EWU_Database_Schema.sql. The guideline suggests four group members; the three supplied names and IDs are recorded without inventing a fourth.','Small2')
table([['Table','Primary key / important fields','Foreign keys'],['EWU_DEPARTMENT','department_id; unique department_name','None'],['EWU_STUDENT','student_id; unique student_no, email; student_name, phone, batch','department_id'],['EWU_FACULTY','faculty_id; faculty_name; unique email; phone','department_id'],['EWU_COURSE','course_id; unique course_code; course_name; credit','None'],['EWU_SECTION','section_id; section_no, semester, room, class_day_time','course_id, faculty_id'],['EWU_ENROLLMENT','enrollment_id; enrollment_date','student_id, section_id'],['EWU_CLASS_SESSION','session_id; session_date, topic, session_type','section_id'],['EWU_ATTENDANCE','attendance_id; status, remarks (Reason)','session_id, student_id'],['EWU_ATTENDANCE_AUDIT','audit_id; attendance_id, old_status, new_status, changed_by, changed_at','Historical identifier only']],[120,235,155])
p('<b>1NF:</b> Every field holds a single value, and each row has an identity primary key. Repeated enrollment and attendance groups are separate rows.')
p('<b>2NF:</b> Student details depend on the student key; course details depend on the course key. Enrollment and attendance facts depend on their complete business keys. Neither repeats student or course descriptions.')
p('<b>3NF:</b> Department names, faculty details, course descriptions, and section assignments are stored in their own entities. Reports obtain descriptions using joins. Attendance percentages are calculated in views rather than stored as redundant values.')
p('<b>Constraints:</b> Required attributes use NOT NULL. Foreign keys prevent orphan references. CHECK constraints limit credit to greater than 0 and at most 6, require a positive section number, restrict session types to Lecture/Lab, and restrict status to Present/Absent/Late. Unique constraints prevent duplicate business facts.')
p('<b>Time representation:</b> class_day_time is a human-readable schedule description. If the system later needs automated timetable conflict detection, day, start time, and end time should become structured schedule rows.')
new()
h('4. Attendance rules and triggers')
p('Attendance % = 100 x (Present + Late) / eligible sessions. Eligible sessions are on or after the enrollment date and on or before today. Missing attendance for an eligible session contributes to absence. A zero denominator returns NULL rather than an invented percentage.')
table([['Classification','Rule'],['Critical','Attendance percentage below 60%'],['Warning','Attendance percentage from 60% to below 75%'],['Outside alert list','Attendance percentage at least 75%, or no denominator']],[150,360])
p('The thresholds are project assumptions for demonstration, not a claim about official EWU policy. Late receives full attendance credit in this version. Only Present, Absent and Late are supported. These decisions are documented so the group can explain or revise them. The PDF allows normalized, justified entity/attribute changes; the three-status list and Reason label follow the final user-approved instructions.')
table([['Trigger','Purpose and observed behavior'],['EWU_ATTENDANCE_GUARD','Rejects inserts or reassignment unless the student was enrolled in the session section on its date. Uses application error -20001.'],['EWU_SESSION_ROSTER','Compound trigger: collects newly inserted sessions and creates default Absent rows after the statement. Deferring roster creation avoids querying a mutating session table.'],['EWU_ATTENDANCE_AUDIT_TRG','Records old/new status, APEX user (or database user), and timestamp whenever a status changes.'],['Final integrity triggers','EWU_ENROLLMENT_ROSTER backfills eligible attendance. EWU_SESSION_HISTORY_GUARD, EWU_ENROLLMENT_HISTORY_GUARD and EWU_ATTENDANCE_IDENTITY_GUARD protect historical membership.']],[165,345])
p('University email triggers normalize case and whitespace, reject an incorrect student domain (-20010), and reject an incorrect faculty domain (-20011). Both rejection tests passed. Official EWU course data: CSE207 Data Structures (4 credits), CSE209 Electrical Circuits (4), CSE302 Database Systems (4.5), and CSE325 Operating Systems (4). Source: fse.ewubd.edu/computer-science-engineering/undergraduate-programs, accessed 9 November 2026.','Small2')
p('<b>Normal workflow:</b> Register student, set up course/section, enroll student, create session, and edit generated attendance rows. Enter enrollments before creating sessions so the roster is complete automatically.')
p('<b>Known edge cases:</b> New or edited eligible enrollments automatically backfill missing attendance rows. Once attendance exists, session section/date and enrollment identity/date changes are blocked to preserve history. Attendance student/session identity is fixed; status and Reason remain editable. These guards complement duplicate and foreign-key constraints.')
new()
h('5. Oracle APEX implementation')
table([['Pages','Feature'],['1','Campus photograph hero, quick actions, workflow guidance and navigation'],['2-3 / 4-5 / 6-7','Students / Faculty / Courses reports and forms'],['8-9 / 10-11 / 12-13','Sections / Enrollments / Class Sessions reports and forms'],['14-15','Session roster with per-student Present / Absent / Late buttons; Reason autosaves'],['16 / 17','Attendance Summary / Low Attendance Alerts'],['18 / 19','Attendance Sheet / Attendance Audit'],['20','Dashboard: status totals, Present by course, Absent by course, at-risk enrollments'],['9999 / 10000+','APEX login and generated administration/activity/about pages']],[145,365])
p('Mark Attendance first selects one course, class date and section/session, then lists each enrolled student once with ID, name, three status buttons and Reason. Status clicks save immediately; Reason saves on blur or Enter. The roster includes student search and a status filter. Its authenticated Ajax callback validates enrollment, date, status, reason length and original values to prevent overwriting a concurrent edit. Other interactive reports provide standard APEX search, filters, sorting and report actions. Available download formats must be checked in the running app; PDF export is not claimed as tested. Authentication uses existing Oracle APEX accounts. The application does not yet implement faculty-only row access or separate student/teacher roles.')
story.append(Image(str(P/'Session_Roster.png'),width=510,height=267))
p('Figure 1. Authenticated session roster: 12 students in one class session, three status buttons per student, Reason, search and status filtering. A clicked status saves one row immediately.','Small2')
new()
h('6. SQL query portfolio')
p('The following original problems and queries were executed in Oracle SQL Workshop. The full runnable SQL and validation block are included in EWU_Queries_and_Tests.sql. The installation script is for an empty schema and must not be rerun over the installed project.')
import re,textwrap
q=(P/'EWU_Queries_and_Tests.sql').read_text()
for block in re.split(r'(?=-- Q\d+)',q):
    if not block.startswith('-- Q'):continue
    block=block.split('-- Integrity')[0].strip()
    title,sql=block.split('\n',1)
    p(escape(title[3:]),'Heading3')
    lines=[]
    for line in sql.splitlines(): lines.extend(textwrap.wrap(line,width=104,replace_whitespace=False,drop_whitespace=False) or [''])
    story.append(Preformatted('\n'.join(lines),styles['Code2']))
new()
h('7. Testing and results')
p('The original query and validation script completed 14 statements: 14 successful, 0 with errors. No invalid EWU database objects were returned. Test data changes used a savepoint and were rolled back.')
table([['Test','Expected result','Observed'],['Duplicate attendance','Unique-key rejection','PASS'],['Student not enrolled in session section','Application error -20001','PASS'],['Invalid status value','CHECK constraint error -2290','PASS'],['Update status','Exactly one audit row added','PASS'],['Create a section 1 session','12 default Absent records','PASS']],[200,250,60])
p('Observed output: ALL 5 TESTS PASSED; TEST CHANGES ROLLED BACK. Four further checks passed: session date protection, enrollment date protection, attendance identity protection, and 10-row enrollment backfill. Final enhancement script: 6 statements successful, 0 errors; no invalid objects. Baseline counts remain 30 students, 45 enrollments, 40 sessions, and 450 attendance records.')
table([['Section ID','Weighted attendance %','Rank'],['1','71.67','1'],['3','68.00','2'],['2','66.67','3'],['4','66.67','3']],[170,170,170])
p('The original critical-enrollment query returned six rows. The updated three-status validation also returned six critical enrollments. Student 007 had 20% attendance in CSE302 and CSE207. Student 014 had 30% in CSE302 and 20% in CSE207. Students 021 and 028 had 30% in CSE302 and CSE209 respectively. A student may therefore appear in more than one course-specific alert.')
p('Additional observed checks: student and faculty email-domain tests passed; all 30 student and 3 faculty demo addresses use the required domains. Course correction script completed 6 statements successfully with zero errors. A live Department filter narrowed 30 students to the expected 6, then was removed.','Small2')
p('<b>Roster runtime tests:</b> CSE302 on 1 October, Section 1 loaded 12 distinct students once each. Present, Absent and Late clicks saved; Reason persisted after class reload. Date, student and status filters passed. The test row was restored to its original status and empty reason. Summary/alerts hide the removed status; Attendance Sheet shows Reason. Four database checks passed (5 statements successful, 0 errors). Broader student/session creation and CSV download acceptance checks remain pending.')
new()
h('8. Challenges and learning')
p('An initial row-level roster trigger caused ORA-04091 because the attendance validation queried the session table while that table was mutating. Replacing roster generation with a compound trigger moved dependent inserts to the after-statement phase. The corrected seed run succeeded with zero errors.')
p('Explicit IDs used in demonstration lookup data required identity counters to be advanced with START WITH LIMIT VALUE. Attendance was modeled as one record per student/session, and uniqueness constraints were used for duplicates instead of relying solely on UI checks.')
p('Insert/update DML is exercised in the installation seed and validation blocks. For example, inserting a class session generates its enrollment roster; changing one attendance status produces exactly one status-audit entry. Validation-only DML uses SAVEPOINT and ROLLBACK, while intentional runtime status changes commit through the authenticated callback.')
p('The main learning outcomes are translating an ER model to relational tables, resolving many-to-many relationships, enforcing integrity close to the data, writing outer joins and correlated subqueries, calculating a defensible attendance metric, and building APEX pages from database objects.')
h('9. Conclusion and future work')
p('The database and APEX application have been created in the NEFA workspace. Required SQL categories and fifteen integrity scenarios passed. The session roster and fractional credit edits passed authenticated runtime checks. Broader form creation and download checks remain listed for final acceptance. The three supplied team members and IDs are included.')
p('Future work can add faculty/student roles, faculty ownership filters, structured timetables, late-arrival weighting, configurable thresholds, session cancellation, richer student names in the fictional dataset, and controlled archival/deletion workflows.')
h('Submission and demonstration checklist')
p('1. Complete the remaining broader acceptance checks as listed in the test notes.<br/>2. Verify the three supplied team names and IDs.<br/>3. Export App 25777 from App Builder for an application backup. Export was blocked by Chrome (ERR_BLOCKED_BY_CLIENT); no export file is claimed.<br/>4. Submit the final report, installation SQL, query/test SQL, and application export according to the instructor\'s submission channel.<br/>5. During the demonstration, create a session, inspect the generated roster, edit one status, and show its audit entry and summary impact.')
p('The package includes the installation source, queries/tests, captured SQL test results, this report, and a README. The APEX application itself is saved in the workspace. Export was blocked by Chrome. A separate detailed ER diagram is included in PDF, SVG and PNG with editable DOT source. Login and home styling are saved. The session roster, filters, status saves, Reason autosave and fractional credits were verified in the authenticated app.')
new()
h('10. Runtime form and report evidence')
p('These screenshots were captured from the authenticated APEX application on 10 November 2026. The course form shows a persisted fractional credit value; no data was changed during this screenshot capture.')
story.append(Image(str(P/'Course_Form.png'),width=330,height=281))
p('Figure 2. CSE302 Database Systems edit form with Credit 4.5. The earlier save/reopen test passed.','Small2')
story.append(Image(str(P/'Attendance_Summary.png'),width=510,height=206))
p('Figure 3. Interactive attendance summary. For the first visible CSE302 enrollment: 6 Present + 2 Late over 10 sessions gives 80%. The removed-status count is not exposed. Search and report actions are available.','Small2')
new()
h('11. Dashboard and chart evidence')
p('All four dashboard visualizations rendered in the authenticated app. Counts describe the fictional demo dataset, not official student attendance. Present Records by Course counts Present only; attendance percentages separately count Present plus Late.')
story.append(Image(str(P/'Dashboard_Status_Courses.png'),width=510,height=230))
p('Figure 4. Status totals and Present records by course. Recorded baseline: 268 Present, 142 Absent and 40 Late, totaling 450 attendance records.','Small2')
story.append(Image(str(P/'Dashboard_Absence_Risk.png'),width=510,height=226))
p('Figure 5. Absences by course and at-risk enrollment distribution. Risk is calculated per enrollment; a student can appear in multiple course alerts. Six enrollments were Critical in the latest SQL validation.','Small2')
p('<b>Acceptance boundaries:</b> Roster status saving, Reason persistence, roster filters, decimal-credit persistence, summary reporting and rendering of all four charts were observed. Student/session creation through every form and CSV/PDF download have not been exhaustively tested. The APEX application export is not included because the browser blocked its download.','Small2')
def footer(c,doc):
    c.setStrokeColor(colors.HexColor('#b7cdd7'));c.line(42,38,553,38)
    c.setFont('Helvetica',8);c.setFillColor(colors.HexColor('#456273'))
    c.drawString(42,25,'CSE302 | EWU Attendance Management System | App 25777')
    c.drawRightString(553,25,str(doc.page))
SimpleDocTemplate(str(P/'EWU_Project_Report.pdf'),pagesize=(595,842),rightMargin=42,leftMargin=42,topMargin=40,bottomMargin=52).build(story,onFirstPage=footer,onLaterPages=footer)
print(P/'EWU_Project_Report.pdf')
