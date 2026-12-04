declare
 l_id number; l_n number;
begin
 savepoint roster_validation;
 select min(attendance_id) into l_id from ewu_attendance;
 begin
  update ewu_attendance set status='Excused' where attendance_id=l_id;
  raise_application_error(-20999,'Removed status was accepted');
 exception when others then if sqlcode<>-2290 then raise; end if; end;
 dbms_output.put_line('PASS: removed status rejected');
 for r in (select 'Present' status from dual union all select 'Absent' from dual union all select 'Late' from dual) loop
  update ewu_attendance set status=r.status where attendance_id=l_id;
 end loop;
 dbms_output.put_line('PASS: all three supported statuses accepted');
 select count(*) into l_n from ewu_attendance where status not in ('Present','Absent','Late');
 if l_n<>0 then raise_application_error(-20998,'Unsupported status remains'); end if;
 dbms_output.put_line('PASS: all attendance uses three statuses');
 select count(*) into l_n from ewu_attendance_summary where attendance_pct<>round(100*(present_count+late_count)/nullif(total_sessions,0),2);
 if l_n<>0 then raise_application_error(-20997,'Wrong denominator'); end if;
 dbms_output.put_line('PASS: percentage uses all eligible sessions');
 rollback to roster_validation;
 dbms_output.put_line('ALL 4 ROSTER TESTS PASSED; TEST CHANGES ROLLED BACK');
exception when others then rollback to roster_validation;raise;
end;
/
select status,count(*) records from ewu_attendance group by status order by status;
select section_id,round(100*sum(present_count+late_count)/nullif(sum(total_sessions),0),2) attendance_pct from ewu_attendance_summary group by section_id order by section_id;
select count(*) critical_enrollments from ewu_at_risk where risk_level='Critical';
select object_name,status from user_objects where object_name like 'EWU%' and status<>'VALID';
