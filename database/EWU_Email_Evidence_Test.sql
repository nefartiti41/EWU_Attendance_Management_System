-- Run in a TEST copy through SQL Scripts with DBMS_OUTPUT enabled.
-- This catches expected domain errors and restores all changes.
DECLARE
  l_id NUMBER;
BEGIN
  SAVEPOINT email_evidence;
  SELECT MIN(student_id) INTO l_id FROM ewu_student;
  IF l_id IS NULL THEN RAISE_APPLICATION_ERROR(-20990,'Need a demo student'); END IF;
  BEGIN
    UPDATE ewu_student SET email='demo.student1@gmail.com' WHERE student_id=l_id;
    RAISE_APPLICATION_ERROR(-20991,'FAIL: invalid student email accepted');
  EXCEPTION WHEN OTHERS THEN
    IF SQLCODE=-20010 THEN DBMS_OUTPUT.PUT_LINE('PASS student: '||SQLERRM);
    ELSE RAISE; END IF;
  END;
  SELECT MIN(faculty_id) INTO l_id FROM ewu_faculty;
  IF l_id IS NULL THEN RAISE_APPLICATION_ERROR(-20992,'Need a demo faculty'); END IF;
  BEGIN
    UPDATE ewu_faculty SET email='demo.faculty1@std.ewubd.edu' WHERE faculty_id=l_id;
    RAISE_APPLICATION_ERROR(-20993,'FAIL: invalid faculty email accepted');
  EXCEPTION WHEN OTHERS THEN
    IF SQLCODE=-20011 THEN DBMS_OUTPUT.PUT_LINE('PASS faculty: '||SQLERRM);
    ELSE RAISE; END IF;
  END;
  ROLLBACK TO email_evidence;
EXCEPTION WHEN OTHERS THEN
  ROLLBACK TO email_evidence;
  RAISE;
END;
/
