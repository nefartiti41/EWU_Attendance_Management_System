from pathlib import Path
import subprocess
from html import escape
P=Path(__file__).parent
entities={
'Department':['PK department_id','UQ department_name'],
'Student':['PK student_id','UQ student_no','student_name','FK department_id','UQ email','phone','batch'],
'Faculty':['PK faculty_id','faculty_name','FK department_id','UQ email','phone'],
'Course':['PK course_id','UQ course_code','course_name','credit'],
'Section':['PK section_id','FK course_id','FK faculty_id','section_no','semester','room','class_day_time','UQ (course_id, section_no, semester)'],
'Enrollment':['PK enrollment_id','FK student_id','FK section_id','enrollment_date','UQ (student_id, section_id)'],
'Class_Session':['PK session_id','FK section_id','session_date','topic','session_type','UQ (section_id, session_date, session_type)'],
'Attendance':['PK attendance_id','FK session_id','FK student_id','status','remarks','UQ (session_id, student_id)'],
'Attendance_Audit':['PK audit_id','attendance_id (historical ID)','old_status','new_status','changed_by','changed_at']}
s=['digraph ER {','graph [rankdir=TB, bgcolor="white", pad=0.5, nodesep=0.7, ranksep=0.8, splines=polyline, label="EWU Attendance Management System | Physical ER Diagram\nPK = primary key   FK = foreign key   UQ = unique\nEach solid edge: one parent to zero or more children; each child has one required parent.", labelloc=t, fontsize=20, fontname="Helvetica"];','node [shape=plain,fontname="Helvetica"];','edge [fontname="Helvetica",fontsize=10,color="#526a82",dir=both,arrowtail=tee,arrowhead=crow];']
for name,fields in entities.items():
 rows=''.join('<TR><TD ALIGN="LEFT">'+escape(f)+'</TD></TR>' for f in fields)
 s.append(f'{name} [label=<<TABLE BORDER="1" CELLBORDER="0" CELLSPACING="0" CELLPADDING="7" COLOR="#224a70"><TR><TD BGCOLOR="#224a70"><FONT COLOR="white"><B>{name.replace("_"," ")}</B></FONT></TD></TR>{rows}</TABLE>>];')
for a,b in [('Department','Student'),('Department','Faculty'),('Faculty','Section'),('Course','Section'),('Student','Enrollment'),('Section','Enrollment'),('Section','Class_Session'),('Class_Session','Attendance'),('Student','Attendance')]:
 s.append(f'{a} -> {b} [taillabel="1",headlabel="0..*",labeldistance=2];')
s += ['Attendance -> Attendance_Audit [style=dashed,dir=forward,arrowhead=normal,label="status-change trigger\nlogical reference; no FK"];','{rank=same;Student;Faculty;Course;}','{rank=same;Enrollment;Class_Session;}','}']
(P/'EWU_ER_Diagram.dot').write_text('\n'.join(s))
for fmt in ['pdf','svg','png']:
 subprocess.run(['dot','-T'+fmt,'-Gdpi=150',str(P/'EWU_ER_Diagram.dot'),'-o',str(P/('EWU_ER_Diagram.'+fmt))],check=True)
print('ER diagram rendered')
