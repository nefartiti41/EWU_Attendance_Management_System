from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,Image,Preformatted,KeepTogether
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
P=Path(__file__).parent;O=P.parent/'deliverables';O.mkdir(exist_ok=True)
for n,f in [('EWU','DejaVuSans.ttf'),('EWU-Bold','DejaVuSans-Bold.ttf'),('EWU-Mono','DejaVuSansMono.ttf')]:pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/'+f))
st=getSampleStyleSheet();st['BodyText'].fontName='EWU';st['BodyText'].fontSize=9;st['BodyText'].leading=13
for n in ['Title','Heading1','Heading2','Heading3']:st[n].fontName='EWU-Bold';st[n].textColor=colors.HexColor('#183b59')
st['Title'].fontSize=26;st['Title'].leading=32
st.add(ParagraphStyle(name='Tiny',fontName='EWU',fontSize=7.7,leading=10.5))
st.add(ParagraphStyle(name='TH',fontName='EWU-Bold',fontSize=7.7,leading=10.5,textColor=colors.white))
st.add(ParagraphStyle(name='SQL',fontName='EWU-Mono',fontSize=7,leading=10))
a=[]
def p(t,style='BodyText'):a.extend([Paragraph(t,st[style]),Spacer(1,7)])
def h(t):p(t,'Heading1')
def new():a.append(PageBreak())
def tab(rows,widths):
 t=Table([[Paragraph(escape(str(c)),st['TH'] if i==0 else st['Tiny']) for c in r] for i,r in enumerate(rows)],colWidths=widths,repeatRows=1,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#183b59')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#eef4fa'),colors.white]),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]));a.extend([t,Spacer(1,12)])
def entity(name,purpose,rows,rules):
 p(name,'Heading2');p(purpose);tab([['Column','Oracle data type','Null / default','Key and meaning']]+rows,[107,103,99,202]);p('<b>Rules:</b> '+rules)
I='NOT NULL; identity'
p('CSE302 | Database Systems | Fall 2026','Heading2');p('Detailed Database<br/>Schema &amp; Data Dictionary','Title');p('East West University Attendance Management System<br/>Oracle APEX application 25777 | NEFA<br/>Prepared 10 November 2026')
tab([['Team member','Student ID'],['Taskina Islam Titi','2024-3-60-644'],['Afia Shahana Chowdhury','2024-1-60-069'],['Masuma Akter','2024-3-60-529']],[300,211])
p('Instructor: Sanzana Karim Lora. Source: the supplied four-page CSE302 Mini Project Guidelines, especially Sections 3-7. The guidelines suggest seven core entities; this implementation keeps all seven and adds Department and Attendance Audit.')
tab([['Requirement','Schema response'],['ER model and 3NF','Nine entities; Enrollment resolves Student-Section M:N.'],['PK / FK / NOT NULL / UNIQUE / CHECK','Column-by-column dictionary and explicit business keys below.'],['Realistic sample data','Official course names/credits; clearly fictional people and attendance.'],['Joins, aggregation and subqueries','Three reporting views and eleven original query problems.'],['Forms, reports, dashboard and filters','APEX pages 1-20; one-session attendance roster with immediate saving.'],['Quality and bonus triggers','Nine triggers; authenticated roster API; captured validation results.']],[160,351])
p('<b>Final user-approved choices:</b> statuses are Present, Absent and Late. The visible field label is Reason; its existing physical column is REMARKS. Credit supports one decimal place, such as 4.5. These choices revise the PDF\'s suggested attributes without changing the normalized entity structure.')
new();h('1. Physical ER diagram')
p('Solid links are enforced foreign keys. Each child requires one parent; a parent may have zero or many children. The dashed audit link is logical, not a foreign key.')
a.append(Image(str(P/'EWU_ER_Diagram.png'),width=350,height=600))
p('For unlimited zoom, use the separate vector EWU_ER_Diagram.pdf in the project package. Attribute details are expanded on the following pages.','Tiny')
new();h('2. Department and Student')
entity('EWU_DEPARTMENT','Stores department names once; students and faculty reference the same directory.',[
['DEPARTMENT_ID','NUMBER',I,'PK; generated surrogate identifier.'],['DEPARTMENT_NAME','VARCHAR2(100)','NOT NULL','UNIQUE; department name.']], 'A department can exist with no students or faculty. No department name is copied into a child table.')
entity('EWU_STUDENT','Stores one registered student per row. Student number is the visible university identifier; the primary key is internal.',[
['STUDENT_ID','NUMBER',I,'PK; internal student identifier.'],['STUDENT_NO','VARCHAR2(20)','NOT NULL','UNIQUE; visible university student number.'],['STUDENT_NAME','VARCHAR2(100)','NOT NULL','Student name.'],['DEPARTMENT_ID','NUMBER','NOT NULL','FK -> EWU_DEPARTMENT.DEPARTMENT_ID.'],['EMAIL','VARCHAR2(150)','NOT NULL','UNIQUE; student university email.'],['PHONE','VARCHAR2(20)','NULL allowed','Contact number; text preserves leading zero.'],['BATCH','VARCHAR2(20)','NOT NULL','Intake/batch description, e.g. Spring 2026.']], 'Email is trimmed and lowercased by a trigger and must match the exact @std.ewubd.edu domain. STUDENT_NO format is not restricted by a database pattern; supplied team IDs identify report authors, not fabricated attendance records.')
new();h('3. Faculty and Course')
entity('EWU_FACULTY','Stores faculty contact and department details independently of teaching assignments.',[
['FACULTY_ID','NUMBER',I,'PK; internal faculty identifier.'],['FACULTY_NAME','VARCHAR2(100)','NOT NULL','Faculty name.'],['DEPARTMENT_ID','NUMBER','NOT NULL','FK -> EWU_DEPARTMENT.DEPARTMENT_ID.'],['EMAIL','VARCHAR2(150)','NOT NULL','UNIQUE; faculty university email.'],['PHONE','VARCHAR2(20)','NULL allowed','Contact number.']], 'The email trigger trims and lowercases input and requires @ewubd.edu. The student subdomain is not accepted for faculty.')
entity('EWU_COURSE','Stores the course catalog separately from semester-specific sections.',[
['COURSE_ID','NUMBER',I,'PK; course identifier.'],['COURSE_CODE','VARCHAR2(20)','NOT NULL','UNIQUE; catalog code, e.g. CSE302.'],['COURSE_NAME','VARCHAR2(150)','NOT NULL','Published course title.'],['CREDIT','NUMBER(3,1)','NOT NULL','CHECK: CREDIT > 0 AND CREDIT <= 6. One decimal place.']], 'APEX form/report number formatting preserves fractional credits. The catalog may contain courses without any current section.')
tab([['Course code','Course title','Credits'],['CSE207','Data Structures','4.0'],['CSE209','Electrical Circuits','4.0'],['CSE302','Database Systems','4.5'],['CSE325','Operating Systems','4.0']],[100,311,100])
p('Course source: https://fse.ewubd.edu/computer-science-engineering/undergraduate-programs (verified 9 November 2026). Course names/credits are official catalog facts; sample faculty, sections and schedules are fictional.','Tiny')
new();h('4. Section and Enrollment')
entity('EWU_SECTION','Represents one offering of a course in one semester under one faculty member.',[
['SECTION_ID','NUMBER',I,'PK; section offering identifier.'],['COURSE_ID','NUMBER','NOT NULL','FK -> EWU_COURSE.COURSE_ID.'],['FACULTY_ID','NUMBER','NOT NULL','FK -> EWU_FACULTY.FACULTY_ID.'],['SECTION_NO','NUMBER','NOT NULL','CHECK: SECTION_NO > 0.'],['SEMESTER','VARCHAR2(30)','NOT NULL','Offering semester, e.g. Fall 2026.'],['ROOM','VARCHAR2(30)','NULL allowed','Room label.'],['CLASS_DAY_TIME','VARCHAR2(100)','NULL allowed','Human-readable schedule.']], 'EWU_SECTION_UK = UNIQUE(COURSE_ID, SECTION_NO, SEMESTER). A course can reuse a section number in another semester. Faculty and course department compatibility is not constrained in this version.')
entity('EWU_ENROLLMENT','Associative entity resolving the many-to-many Student-Section relationship.',[
['ENROLLMENT_ID','NUMBER',I,'PK; enrollment identifier.'],['STUDENT_ID','NUMBER','NOT NULL','FK -> EWU_STUDENT.STUDENT_ID.'],['SECTION_ID','NUMBER','NOT NULL','FK -> EWU_SECTION.SECTION_ID.'],['ENROLLMENT_DATE','DATE','NOT NULL; TRUNC(SYSDATE)','Date from which attendance eligibility starts.']], 'EWU_ENROLLMENT_UK = UNIQUE(STUDENT_ID, SECTION_ID). A student can enroll in many sections; a section can contain many students. Trigger backfills eligible rosters; history protection blocks identity/date changes or deletion once attendance exists.')
new();h('5. Class Session and Attendance')
entity('EWU_CLASS_SESSION','Represents one dated Lecture or Lab belonging to a section.',[
['SESSION_ID','NUMBER',I,'PK; dated class session identifier.'],['SECTION_ID','NUMBER','NOT NULL','FK -> EWU_SECTION.SECTION_ID.'],['SESSION_DATE','DATE','NOT NULL','Class date used by the attendance roster.'],['TOPIC','VARCHAR2(200)','NOT NULL','Topic/module covered by this class.'],['SESSION_TYPE','VARCHAR2(10)',"NOT NULL; 'Lecture'","CHECK: 'Lecture' or 'Lab'."]], 'EWU_SESSION_UK = UNIQUE(SECTION_ID, SESSION_DATE, SESSION_TYPE). This permits one Lecture and one Lab for a section on a date, but not two lectures on that date. An after-statement roster trigger generates default Absent records for eligible enrollments.')
entity('EWU_ATTENDANCE','One student\'s attendance for one class session. The roster edits one row at a time, not all modules for a student.',[
['ATTENDANCE_ID','NUMBER',I,'PK; attendance identifier.'],['SESSION_ID','NUMBER','NOT NULL','FK -> EWU_CLASS_SESSION.SESSION_ID.'],['STUDENT_ID','NUMBER','NOT NULL','FK -> EWU_STUDENT.STUDENT_ID.'],['STATUS','VARCHAR2(10)',"NOT NULL; 'Absent'","CHECK: Present / Absent / Late only."],['REMARKS','VARCHAR2(250)','NULL allowed','Visible label: Reason; short explanation.']], 'EWU_ATTENDANCE_UK = UNIQUE(SESSION_ID, STUDENT_ID). Enrollment eligibility is enforced by a trigger; session and student identity cannot be reassigned after creation. Status changes create an audit entry; Reason-only edits do not create status-audit rows.')
new();h('6. Attendance Audit and relationships')
entity('EWU_ATTENDANCE_AUDIT','Records the before/after values of attendance status changes.',[
['AUDIT_ID','NUMBER',I,'PK; audit event identifier.'],['ATTENDANCE_ID','NUMBER','NOT NULL','Historical source identifier; deliberately no FK.'],['OLD_STATUS','VARCHAR2(10)','NULL allowed','Status before the update.'],['NEW_STATUS','VARCHAR2(10)','NULL allowed','Status after the update.'],['CHANGED_BY','VARCHAR2(255)','NOT NULL','APEX app user, or database user fallback.'],['CHANGED_AT','TIMESTAMP','NOT NULL; SYSTIMESTAMP','Timestamp of the status change.']], 'The trigger inserts only when status actually changes. Raw history is retained; legacy values display as Legacy status in the application. The application offers read-only audit reporting. Direct database permissions are not an append-only enforcement policy.')
tab([['Parent','Child','Cardinality / implementation'],['Department','Student; Faculty','1 -> 0..many each; required FK in child.'],['Course','Section','1 -> 0..many; COURSE_ID FK.'],['Faculty','Section','1 -> 0..many; FACULTY_ID FK.'],['Student','Enrollment; Attendance','1 -> 0..many each; STUDENT_ID FK.'],['Section','Enrollment; Class Session','1 -> 0..many each; SECTION_ID FK.'],['Class Session','Attendance','1 -> 0..many; SESSION_ID FK.'],['Attendance','Attendance Audit','1 -> 0..many logically; trigger, no FK.']],[120,145,246])
p('No foreign key uses ON DELETE CASCADE. Oracle prevents removal of referenced parent rows while their children remain. PK and UNIQUE constraints receive supporting unique indexes; additional FK/report indexes are recommendations, not claimed installed objects.','Tiny')
new();h('7. Normalization and integrity')
tab([['Entity','Functional dependency / 3NF rationale'],['Department','department_id -> department_name. Name is not repeated in Student/Faculty.'],['Student','student_id -> student_no, name, department_id, email, phone, batch. Student number and email are alternate keys.'],['Faculty','faculty_id -> name, department_id, email, phone. Teaching assignments remain in Section.'],['Course','course_id -> code, name, credit. Catalog descriptions are not repeated in Section.'],['Section','section_id -> course_id, faculty_id, section_no, semester, room, schedule. Composite business key also identifies an offering.'],['Enrollment','(student_id, section_id) -> enrollment_date. No copied student or course description.'],['Class Session','(section_id, date, type) -> topic. Section/course descriptions stay in their own tables.'],['Attendance','(session_id, student_id) -> status, reason. Percentage is derived rather than stored.'],['Attendance Audit','audit_id -> historical identifier, statuses, actor, time. Each row is a separate event.']],[105,406])
p('<b>1NF:</b> attributes contain single values and repeated enrollments/sessions are separate rows. The schedule field is treated as one display description, not a queryable list of structured meeting times.')
p('<b>2NF:</b> non-key facts depend on the complete natural business key; enrollment date belongs to the student-section pair, and status belongs to the student-session pair.')
p('<b>3NF:</b> department, faculty, course and student descriptions are stored once. Joining through foreign keys supplies names without transitive copies. Attendance percentages and risk levels are computed in views.')
p('<b>Assumptions and limits:</b> semester and batch are text labels, not separate entities. The schema does not enforce integer SECTION_NO, nonnegative chronological dates, or timetable overlap rules. Oracle DATE can store time; the UI/demo data use dates. For multiple same-type meetings per day, extend the session business key with a period/start time.')
new();h('8. Triggers, views and saving')
tab([['Trigger','Purpose'],['EWU_ATTENDANCE_GUARD','Reject student/session pairs without eligible enrollment; -20001.'],['EWU_ATTENDANCE_AUDIT_TRG','Record actual status transitions with actor and timestamp.'],['EWU_SESSION_ROSTER','Compound trigger creates default Absent records after session insertion.'],['EWU_SESSION_HISTORY_GUARD','Block changing a session section/date when attendance exists; -20002.'],['EWU_ENROLLMENT_HISTORY_GUARD','Block historical enrollment changes/deletion; -20003.'],['EWU_ENROLLMENT_ROSTER','Backfill eligible attendance for new/edited enrollments.'],['EWU_ATTENDANCE_IDENTITY_GUARD','Block reassigning attendance to another student/session; -20004.'],['EWU_STUDENT_EMAIL_GUARD','Normalize and validate exact student email domain; -20010.'],['EWU_FACULTY_EMAIL_GUARD','Normalize and validate exact faculty email domain; -20011.']],[205,306])
p('<b>EWU_ATTENDANCE_SUMMARY:</b> one row per enrollment, including student/course/section details, eligible session count, Present/Late/Absent counts and percentage. Sessions must be on or after enrollment date and no later than today. Missing eligible records count as absent. A zero denominator returns NULL. The obsolete compatibility field EXCUSED_COUNT is always zero and hidden from the UI.')
p('<b>Formula:</b> 100 x (Present + Late) / eligible class sessions. Late counts as attendance. EWU_AT_RISK returns Critical below 60%, Warning from 60% to below 75%, and excludes NULL/75%+; these are project rules, not an official EWU policy claim.')
p('<b>EWU_ATTENDANCE_SHEET:</b> joined row-level report of student, course, section, class date/topic, status and Reason. It preserves the internal REMARKS name for compatibility.')
p('<b>EWU_ROSTER_API:</b> authenticated PL/SQL procedure called by Page 14 Ajax callback EWU_ROSTER. The sessions action lists dated classes; roster returns students for one session; save checks supported status, Reason length, eligibility and original status/reason, then updates one attendance row. Concurrent changes produce a reload message rather than silent overwrite.')
new();h('9. DDL reference: core tables')
p('Exact creation statements from the maintained installation source. Unnamed inline PK/FK/NOT NULL/CHECK constraints receive Oracle-generated names; the installed three-status check is EWU_ATTENDANCE_STATUS_CK. This is reference DDL for an empty schema. Do not rerun it against the existing NEFA installation.','Tiny')
import textwrap
src=(P/'EWU_Install.sql').read_text();tables=src.split('create or replace trigger',1)[0]
for line in tables.splitlines():
 if not line.strip():continue
 name=line.split()[2]
 # Break at comma boundaries but avoid splitting NUMBER precision.
 import re
 chunks=re.split(r',(?=[a-z_])',line)
 lines=[]
 for i,c in enumerate(chunks):
  prefix='' if i==0 else '  '
  lines+=textwrap.wrap(prefix+c+(',' if i<len(chunks)-1 else ''),width=99,subsequent_indent='    ',break_long_words=False)
 a.append(KeepTogether([Paragraph(name.upper(),st['Heading3']),Spacer(1,6),Preformatted('\n'.join(lines),st['SQL']),Spacer(1,10)]))
new();h('10. Requirement alignment and evidence')
tab([['PDF section','Delivered evidence'],['3 Design / 4 Core entities','Nine normalized tables, physical ER diagram, full column dictionary and constraints.'],['3 Database / 6 Query categories','Installation/seed SQL and original SELECT, INNER/LEFT/RIGHT JOIN, GROUP BY/HAVING, subquery and analytic problems.'],['3 APEX application','Student/faculty/course/section/enrollment/session forms; one-session attendance buttons; reports, filters, charts and login.'],['5 Implementation','Report describes constraints, triggers, page mapping, source scripts and captured UI evidence.'],['5 Testing / 7 Bonus','Five original, four history/backfill, two email and four three-status integrity scenarios passed; live roster and credit tests recorded.'],['5 Challenges / Conclusion','Mutating-table trigger fix, identity counters, limitations, learning and future work described in report.']],[140,371])
p('<b>Verified baseline:</b> 30 students; 45 enrollments; 40 sessions; 450 attendance rows. Latest recorded status totals: Present 268, Late 40, Absent 142. Latest validation: 5 statements successful, 0 errors; four roster checks passed and test SQL changes rolled back; no invalid EWU objects.')
p('<b>Reproduction:</b> EWU_Database_Schema.sql creates database objects only in a new schema. EWU_Install.sql additionally contains fictional sample data. Source objects have been executed in NEFA; the consolidated installer has not been independently rerun against a second empty schema. Exact generated identity values can differ from the live database, so demo percentages are observations, not an installer-output guarantee.')
p('<b>Outstanding submission details:</b> the PDF suggests four group members; three names/IDs were supplied and are included without inventing a fourth. The APEX application export remains unavailable because the browser blocked its download. Broader form-creation and CSV/PDF-export acceptance checks are distinguished from the passed roster/credit checks.')
p('Source documents: supplied CSE302 EWU Attendance Management System Mini Project Guidelines; maintained EWU_Install.sql; EWU_Roster_Test_Results.txt; EWU_Final_Test_Results.txt. Prepared for the implemented app, including the user\'s later three-status and Reason changes.','Tiny')
def foot(c,d):
 c.setStrokeColor(colors.HexColor('#b7cdd7'));c.line(42,38,553,38);c.setFont('EWU',8);c.setFillColor(colors.HexColor('#456273'));c.drawString(42,25,'CSE302 | Detailed Schema | App 25777');c.drawRightString(553,25,str(d.page))
SimpleDocTemplate(str(O/'EWU_Detailed_Schema.pdf'),pagesize=(595,842),rightMargin=42,leftMargin=42,topMargin=40,bottomMargin=52).build(a,onFirstPage=foot,onLaterPages=foot)
# Object-only companion SQL; keep all schema objects but omit demo DML and sequence adjustment.
before=src.split('insert into ewu_department values',1)[0];after=src.split('create or replace view ewu_attendance_summary',1)[1]
(O/'EWU_Database_Schema.sql').write_text('-- EWU Attendance database objects only. New/empty schema only.\n-- Actual APEX field label for REMARKS is Reason; statuses Present/Absent/Late.\n'+before+'create or replace view ewu_attendance_summary'+after)
print(O/'EWU_Detailed_Schema.pdf')
