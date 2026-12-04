-- Q1: Which students entered in Spring 2026 and have a contact phone?
select student_no,student_name,email from ewu_student where batch='Spring 2026' and phone is not null order by student_no;
-- Q2: Which lab sessions occurred after October 15?
select session_id,section_id,session_date,topic from ewu_class_session where session_type='Lab' and session_date>=date '2026-10-15';
-- Q3 INNER JOIN: Show the teaching workload and assigned room for each faculty member.
select f.faculty_name,c.course_code,s.section_no,s.room from ewu_faculty f inner join ewu_section s on s.faculty_id=f.faculty_id inner join ewu_course c on c.course_id=s.course_id order by f.faculty_name;
-- Q4 LEFT JOIN: Which catalog courses have not opened any section?
select c.course_code,c.course_name from ewu_course c left join ewu_section s on s.course_id=c.course_id where s.section_id is null;
-- Q5 RIGHT JOIN: Include departments with zero registered students in a registration count.
select d.department_name,count(st.student_id) student_count from ewu_student st right join ewu_department d on d.department_id=st.department_id group by d.department_name;
-- Q6 GROUP BY HAVING: Find sections with at least ten enrolled students.
select section_id,count(*) enrollment_count from ewu_enrollment group by section_id having count(*)>=10;
-- Q7: Which courses have at least five Late records?
select c.course_code,count(*) late_records from ewu_attendance a join ewu_class_session cs on cs.session_id=a.session_id join ewu_section s on s.section_id=cs.section_id join ewu_course c on c.course_id=s.course_id where a.status='Late' group by c.course_code having count(*)>=5;
-- Q8 SUBQUERY: Which students take both Database Systems and Data Structures?
select st.student_no,st.student_name from ewu_student st where st.student_id in (select e.student_id from ewu_enrollment e join ewu_section s on s.section_id=e.section_id join ewu_course c on c.course_id=s.course_id where c.course_code='CSE302') and st.student_id in (select e.student_id from ewu_enrollment e join ewu_section s on s.section_id=e.section_id join ewu_course c on c.course_id=s.course_id where c.course_code='CSE207');
-- Q9 CORRELATED SUBQUERY: Which enrollments outperform their own section average?
select v.student_no,v.course_code,v.section_no,v.attendance_pct from ewu_attendance_summary v where v.attendance_pct>(select avg(x.attendance_pct) from ewu_attendance_summary x where x.section_id=v.section_id);
-- Q10 ANALYTIC: Rank sections by weighted attendance percentage.
select section_id,round(100*sum(present_count+late_count)/nullif(sum(total_sessions),0),2) weighted_pct,dense_rank() over(order by 100*sum(present_count+late_count)/nullif(sum(total_sessions),0) desc) section_rank from ewu_attendance_summary group by section_id;
-- Q11: Show critical enrollments needing intervention.
select student_no,course_code,section_no,attendance_pct,risk_level from ewu_at_risk where risk_level='Critical';
-- Integrity counts and invalid object check.
select 'Students' entity,count(*) total from ewu_student union all select 'Enrollments',count(*) from ewu_enrollment union all select 'Sessions',count(*) from ewu_class_session union all select 'Attendance',count(*) from ewu_attendance;
select object_name,object_type,status from user_objects where object_name like 'EWU_%' and status<>'VALID';
-- Tests use a savepoint and roll back all test-only changes.
declare n number; sid number; aid number; orig varchar2(10); bad number:=0; procedure pass(t varchar2) is begin dbms_output.put_line('PASS: '||t); end; begin
savepoint ewu_test;
select min(session_id) into sid from ewu_class_session where section_id=1;
select min(attendance_id) into aid from ewu_attendance where session_id=sid;
begin insert into ewu_attendance(session_id,student_id,status) select session_id,student_id,status from ewu_attendance where attendance_id=aid; bad:=bad+1; exception when dup_val_on_index then pass('Duplicate attendance blocked'); end;
begin insert into ewu_attendance(session_id,student_id,status) values(sid,30,'Present'); bad:=bad+1; exception when others then if sqlcode=-20001 then pass('Non-enrolled student blocked'); else raise; end if; end;
begin update ewu_attendance set status='Invalid' where attendance_id=aid; bad:=bad+1; exception when others then if sqlcode=-2290 then pass('Invalid status blocked'); else raise; end if; end;
select status into orig from ewu_attendance where attendance_id=aid;
select count(*) into n from ewu_attendance_audit where attendance_id=aid;
update ewu_attendance set status=case orig when 'Present' then 'Late' else 'Present' end where attendance_id=aid;
select count(*)-n into n from ewu_attendance_audit where attendance_id=aid;
if n=1 then pass('Status change audited'); else bad:=bad+1; end if;
insert into ewu_class_session(section_id,session_date,topic,session_type) values(1,date '2026-11-01','Temporary validation session','Lecture') returning session_id into sid;
select count(*) into n from ewu_attendance where session_id=sid and status='Absent';
if n=12 then pass('New session creates 12 Absent roster entries'); else bad:=bad+1; end if;
rollback to ewu_test;
if bad>0 then raise_application_error(-20010,'Failed tests: '||bad); end if;
dbms_output.put_line('ALL 5 TESTS PASSED; TEST CHANGES ROLLED BACK');
exception when others then rollback to ewu_test; raise; end;
/
