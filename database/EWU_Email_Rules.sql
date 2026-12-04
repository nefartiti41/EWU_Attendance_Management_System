-- University email validation. Demo addresses are fictional examples.
create or replace trigger ewu_student_email_guard
before insert or update of email on ewu_student for each row
begin
 :new.email:=lower(trim(:new.email));
 if not regexp_like(:new.email,'^[a-z0-9][a-z0-9._%+-]*@std[.]ewubd[.]edu$') then
  raise_application_error(-20010,'Student email must end with @std.ewubd.edu.');
 end if;
end;
/
create or replace trigger ewu_faculty_email_guard
before insert or update of email on ewu_faculty for each row
begin
 :new.email:=lower(trim(:new.email));
 if not regexp_like(:new.email,'^[a-z0-9][a-z0-9._%+-]*@ewubd[.]edu$') then
  raise_application_error(-20011,'Faculty email must end with @ewubd.edu.');
 end if;
end;
/
