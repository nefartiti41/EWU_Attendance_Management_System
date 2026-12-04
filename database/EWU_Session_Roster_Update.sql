-- Upgrade existing installation. Existing removed-status records become Absent.
update ewu_attendance set status='Absent',remarks=coalesce(remarks,'Previously recorded as an exemption') where status='Excused';
commit;
declare
begin
 for r in (select constraint_name,search_condition_vc from user_constraints where table_name='EWU_ATTENDANCE' and constraint_type='C') loop
  if instr(r.search_condition_vc,'''Excused''')>0 then execute immediate 'alter table ewu_attendance drop constraint '||dbms_assert.simple_sql_name(r.constraint_name); end if;
 end loop;
end;
/
alter table ewu_attendance add constraint ewu_attendance_status_ck check(status in ('Present','Absent','Late'));
create or replace view ewu_attendance_summary as select e.enrollment_id,st.student_no,st.student_name,c.course_code,c.course_name,s.section_no,s.semester,e.section_id,st.student_id,count(cs.session_id) total_sessions,sum(case when a.status='Present' then 1 else 0 end) present_count,sum(case when a.status='Late' then 1 else 0 end) late_count,sum(case when a.status='Absent' or (cs.session_id is not null and a.attendance_id is null) then 1 else 0 end) absent_count,0 excused_count,round(100*sum(case when a.status in ('Present','Late') then 1 else 0 end)/nullif(count(cs.session_id),0),2) attendance_pct from ewu_enrollment e join ewu_student st on st.student_id=e.student_id join ewu_section s on s.section_id=e.section_id join ewu_course c on c.course_id=s.course_id left join ewu_class_session cs on cs.section_id=e.section_id and cs.session_date>=e.enrollment_date and cs.session_date<=trunc(sysdate) left join ewu_attendance a on a.session_id=cs.session_id and a.student_id=e.student_id group by e.enrollment_id,st.student_no,st.student_name,c.course_code,c.course_name,s.section_no,s.semester,e.section_id,st.student_id;
create or replace procedure ewu_roster_api as
 l_action varchar2(20):=apex_application.g_x01;
 l_session number;
 l_id number;
 l_status varchar2(20):=apex_application.g_x04;
 l_reason varchar2(32767):=apex_application.g_x05;
 l_n number;
begin
 if not apex_authentication.is_authenticated then raise_application_error(-20020,'Please sign in again.'); end if;
 if l_action='save' then
  l_session:=to_number(apex_application.g_x02); l_id:=to_number(apex_application.g_x03);
  if l_status is null or l_status not in ('Present','Absent','Late') then raise_application_error(-20021,'Choose Present, Absent or Late.'); end if;
  if length(l_reason)>250 then raise_application_error(-20022,'Reason must be 250 characters or fewer.'); end if;
  update ewu_attendance a set status=l_status,remarks=trim(l_reason)
  where a.attendance_id=l_id and a.session_id=l_session
  and a.status=apex_application.g_x06 and nvl(a.remarks,chr(1))=nvl(apex_application.g_x07,chr(1))
  and exists(select 1 from ewu_class_session cs join ewu_enrollment e on e.section_id=cs.section_id and e.student_id=a.student_id where cs.session_id=a.session_id and cs.session_date>=e.enrollment_date and cs.session_date<=trunc(sysdate));
  if sql%rowcount<>1 then raise_application_error(-20023,'Record changed or unavailable. Reload this class before saving.'); end if;
  commit;
  apex_json.open_object;apex_json.write('ok',true);apex_json.write('status',l_status);apex_json.write('reason',trim(l_reason));apex_json.close_object;
 elsif l_action='sessions' then
  apex_json.open_object;apex_json.write('ok',true);apex_json.open_array('sessions');
  for r in (select cs.session_id,c.course_code,c.course_name,s.section_no,s.semester,to_char(cs.session_date,'YYYY-MM-DD') session_date,cs.topic,cs.session_type from ewu_class_session cs join ewu_section s on s.section_id=cs.section_id join ewu_course c on c.course_id=s.course_id where cs.session_date<=trunc(sysdate) order by cs.session_date desc,c.course_code,s.section_no) loop
   apex_json.open_object;apex_json.write('id',r.session_id);apex_json.write('course',r.course_code||' - '||r.course_name);apex_json.write('section','Section '||r.section_no||' - '||r.semester);apex_json.write('date',r.session_date);apex_json.write('topic',r.topic);apex_json.write('type',r.session_type);apex_json.close_object;
  end loop;apex_json.close_array;apex_json.close_object;
 elsif l_action='roster' then
  l_session:=to_number(apex_application.g_x02);
  select count(*) into l_n from ewu_class_session where session_id=l_session and session_date<=trunc(sysdate);
  if l_n<>1 then raise_application_error(-20024,'Select an existing class session.');end if;
  apex_json.open_object;apex_json.write('ok',true);apex_json.open_array('students');
  for r in (select a.attendance_id,st.student_no,st.student_name,a.status,a.remarks from ewu_attendance a join ewu_student st on st.student_id=a.student_id where a.session_id=l_session order by st.student_no) loop
   apex_json.open_object;apex_json.write('id',r.attendance_id);apex_json.write('studentNo',r.student_no);apex_json.write('name',r.student_name);apex_json.write('status',r.status);apex_json.write('reason',r.remarks);apex_json.close_object;
  end loop;apex_json.close_array;apex_json.close_object;
 else raise_application_error(-20025,'Unknown attendance action.');end if;
exception when others then
 rollback;
 apex_json.open_object;apex_json.write('ok',false);apex_json.write('message',regexp_replace(sqlerrm,'^ORA-[0-9]+: *',''));apex_json.close_object;
end;
/
select status,count(*) from ewu_attendance group by status;
select object_name,status from user_objects where object_name like 'EWU%' and status<>'VALID';
