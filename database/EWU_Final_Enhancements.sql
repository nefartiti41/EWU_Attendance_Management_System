-- Preserve historical roster membership; backfill new eligible enrollments.
create or replace trigger ewu_session_history_guard
before update of section_id, session_date on ewu_class_session for each row
declare n number;
begin
 if :old.section_id <> :new.section_id or :old.session_date <> :new.session_date then
  select count(*) into n from ewu_attendance where session_id=:old.session_id;
  if n>0 then raise_application_error(-20002,'This session has attendance. Keep its section and date unchanged. Create a new session for a different class.'); end if;
 end if;
end;
/
create or replace trigger ewu_enrollment_history_guard
before update or delete on ewu_enrollment for each row
declare n number;
begin
 if deleting or :old.student_id<>:new.student_id or :old.section_id<>:new.section_id or :old.enrollment_date<>:new.enrollment_date then
  select count(*) into n from ewu_attendance a join ewu_class_session s on s.session_id=a.session_id where a.student_id=:old.student_id and s.section_id=:old.section_id;
  if n>0 then raise_application_error(-20003,'This enrollment has attendance history. Its student, section and enrollment date cannot be changed or removed.'); end if;
 end if;
end;
/
create or replace trigger ewu_enrollment_roster
for insert or update on ewu_enrollment compound trigger
 type nums is table of number index by pls_integer;
 type dates is table of date index by pls_integer;
 students nums; sections nums; enrolled dates; n pls_integer:=0;
 after each row is begin
  n:=n+1; students(n):=:new.student_id; sections(n):=:new.section_id; enrolled(n):=:new.enrollment_date;
 end after each row;
 after statement is begin
  for i in 1..n loop
   insert into ewu_attendance(session_id,student_id,status)
   select s.session_id,students(i),'Absent' from ewu_class_session s
   where s.section_id=sections(i) and s.session_date>=enrolled(i)
   and not exists(select 1 from ewu_attendance a where a.session_id=s.session_id and a.student_id=students(i));
  end loop;
 end after statement;
end;
/
-- Attendance identity is fixed after creation; edit status/remarks instead.
create or replace trigger ewu_attendance_identity_guard
before update of session_id, student_id on ewu_attendance for each row
begin
 if :old.session_id<>:new.session_id or :old.student_id<>:new.student_id then
  raise_application_error(-20004,'Keep the student and session unchanged. Edit status or remarks on the correct attendance record.');
 end if;
end;
/
select object_name,status from user_objects where object_name like 'EWU_%' and status<>'VALID';
declare
 sid number; eid number; aid number; cnt number; passed number:=0;
begin
 savepoint final_checks;
 select min(session_id) into sid from ewu_class_session where section_id=1;
 select min(enrollment_id) into eid from ewu_enrollment where section_id=1;
 select min(attendance_id) into aid from ewu_attendance where session_id=sid;
 begin update ewu_class_session set session_date=session_date+100 where session_id=sid;
  raise_application_error(-20999,'Session protection failed');
 exception when others then if sqlcode=-20002 then passed:=passed+1; else raise; end if; end;
 begin update ewu_enrollment set enrollment_date=enrollment_date+1 where enrollment_id=eid;
  raise_application_error(-20999,'Enrollment protection failed');
 exception when others then if sqlcode=-20003 then passed:=passed+1; else raise; end if; end;
 begin update ewu_attendance set student_id=30 where attendance_id=aid;
  raise_application_error(-20999,'Attendance protection failed');
 exception when others then if sqlcode in(-20004,-20001) then passed:=passed+1; else raise; end if; end;
 insert into ewu_enrollment(student_id,section_id,enrollment_date) values(30,1,date '2026-09-01');
 select count(*) into cnt from ewu_attendance a join ewu_class_session s on s.session_id=a.session_id where a.student_id=30 and s.section_id=1;
 if cnt<>10 then raise_application_error(-20999,'Expected 10 backfilled records, got '||cnt); end if;
 passed:=passed+1;
 rollback to final_checks;
 dbms_output.put_line('ALL '||passed||' FINAL CHECKS PASSED; TEST CHANGES ROLLED BACK');
exception when others then rollback to final_checks; raise;
end;
/
