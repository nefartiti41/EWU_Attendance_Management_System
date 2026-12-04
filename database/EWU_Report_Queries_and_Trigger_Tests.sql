-- EWU report evidence: executed 4 December 2026. Tests roll back all mutations.
-- Read-only query outputs use the live demonstration dataset.

-- Q01: Which CSE students are registered? List the first five by name.
SELECT student_no AS Q01_STUDENT_ID, student_name FROM ewu_student WHERE department_id = 1 ORDER BY student_name FETCH FIRST 5 ROWS ONLY;

-- Q02: Which courses have fractional credit values?
SELECT course_code AS Q02_COURSE, course_name, credit FROM ewu_course WHERE credit <> TRUNC(credit) ORDER BY course_code;

-- Q03: Which faculty member teaches each course section?
SELECT c.course_code AS Q03_COURSE, s.section_no, f.faculty_name FROM ewu_section s INNER JOIN ewu_course c ON c.course_id=s.course_id INNER JOIN ewu_faculty f ON f.faculty_id=s.faculty_id ORDER BY c.course_code,s.section_no;

-- Q04: How many enrollments does each student have, including students with none?
SELECT st.student_no AS Q04_STUDENT_ID, COUNT(e.enrollment_id) AS enrollments FROM ewu_student st LEFT JOIN ewu_enrollment e ON e.student_id=st.student_id GROUP BY st.student_no ORDER BY st.student_no FETCH FIRST 5 ROWS ONLY;

-- Q05: How many sections does each course have, including courses without sections?
SELECT c.course_code AS Q05_COURSE, COUNT(s.section_id) AS sections FROM ewu_section s RIGHT JOIN ewu_course c ON c.course_id=s.course_id GROUP BY c.course_code ORDER BY c.course_code;

-- Q06: How many attendance records have each status?
SELECT status AS Q06_STATUS, COUNT(*) AS total FROM ewu_attendance GROUP BY status ORDER BY status;

-- Q07: Which students have at least five absences?
SELECT st.student_no AS Q07_STUDENT_ID, COUNT(*) AS absences FROM ewu_attendance a JOIN ewu_student st ON st.student_id=a.student_id WHERE a.status='Absent' GROUP BY st.student_no HAVING COUNT(*)>=5 ORDER BY absences DESC,st.student_no FETCH FIRST 5 ROWS ONLY;

-- Q08: Which courses have credits above the average course credit?
SELECT course_code AS Q08_COURSE, credit FROM ewu_course WHERE credit > (SELECT AVG(credit) FROM ewu_course) ORDER BY course_code;

-- Q09: Which students have no enrollment?
SELECT st.student_no AS Q09_STUDENT_ID,st.student_name FROM ewu_student st WHERE NOT EXISTS (SELECT 1 FROM ewu_enrollment e WHERE e.student_id=st.student_id) ORDER BY st.student_no;

-- Q10: Rank course sections by attendance percentage using a CTE and window function.
WITH rates AS (SELECT s.section_id,c.course_code,s.section_no,ROUND(100*SUM(CASE WHEN a.status IN ('Present','Late') THEN 1 ELSE 0 END)/NULLIF(COUNT(a.attendance_id),0),2) AS pct FROM ewu_section s JOIN ewu_course c ON c.course_id=s.course_id LEFT JOIN ewu_class_session cs ON cs.section_id=s.section_id AND cs.session_date<=TRUNC(SYSDATE) LEFT JOIN ewu_attendance a ON a.session_id=cs.session_id GROUP BY s.section_id,c.course_code,s.section_no) SELECT course_code AS Q10_COURSE,section_no,pct,DENSE_RANK() OVER (ORDER BY pct DESC NULLS LAST) AS rank FROM rates ORDER BY rank,course_code;

-- beforeEmail
SELECT 'Student' AS EMAIL_TEST,student_no AS identity,email FROM ewu_student WHERE student_id=(SELECT MIN(student_id) FROM ewu_student) UNION ALL SELECT 'Faculty',TO_CHAR(faculty_id),email FROM ewu_faculty WHERE faculty_id=(SELECT MIN(faculty_id) FROM ewu_faculty)
;

-- studentBad
BEGIN
  UPDATE ewu_student SET email='invalid.student@gmail.com'
  WHERE student_id=(SELECT MIN(student_id) FROM ewu_student);
  ROLLBACK;
  RAISE_APPLICATION_ERROR(-20999,'FAIL: invalid email accepted');
EXCEPTION WHEN OTHERS THEN
  ROLLBACK;
  RAISE;
END;
/

-- facultyBad
BEGIN
  UPDATE ewu_faculty SET email='invalid.faculty@gmail.com'
  WHERE faculty_id=(SELECT MIN(faculty_id) FROM ewu_faculty);
  ROLLBACK;
  RAISE_APPLICATION_ERROR(-20999,'FAIL: invalid email accepted');
EXCEPTION WHEN OTHERS THEN
  ROLLBACK;
  RAISE;
END;
/

-- auditTest
DECLARE
 v_id NUMBER; v_old VARCHAR2(10); v_new VARCHAR2(10);
 v_before NUMBER; v_after NUMBER; v_restored NUMBER;
BEGIN
 SELECT attendance_id,status INTO v_id,v_old FROM ewu_attendance ORDER BY attendance_id FETCH FIRST 1 ROW ONLY;
 SELECT COUNT(*) INTO v_before FROM ewu_attendance_audit WHERE attendance_id=v_id;
 DBMS_OUTPUT.PUT_LINE('BEFORE: ID='||v_id||', status='||v_old||', audit rows='||v_before);
 v_new:=CASE WHEN v_old='Present' THEN 'Late' ELSE 'Present' END;
 UPDATE ewu_attendance SET status=v_new WHERE attendance_id=v_id;
 SELECT COUNT(*) INTO v_after FROM ewu_attendance_audit WHERE attendance_id=v_id;
 DBMS_OUTPUT.PUT_LINE('AFTER: status='||v_new||', audit rows='||v_after||', added='||(v_after-v_before));
 FOR r IN (SELECT old_status,new_status,changed_by FROM ewu_attendance_audit WHERE attendance_id=v_id ORDER BY audit_id DESC FETCH FIRST 1 ROW ONLY) LOOP
 DBMS_OUTPUT.PUT_LINE('AUDIT: '||r.old_status||' -> '||r.new_status||'; actor='||r.changed_by);
 END LOOP;
 ROLLBACK;
 SELECT COUNT(*) INTO v_restored FROM ewu_attendance_audit WHERE attendance_id=v_id;
 DBMS_OUTPUT.PUT_LINE('RESTORED: audit rows='||v_restored||'; original attendance preserved');
EXCEPTION WHEN OTHERS THEN ROLLBACK; RAISE;
END;
/

-- rosterTest
DECLARE
 v_section NUMBER; v_session NUMBER; v_expected NUMBER; v_actual NUMBER; v_restored NUMBER; v_day DATE;
BEGIN
 SELECT MIN(section_id) INTO v_section FROM ewu_section;
 SELECT MIN(d) INTO v_day FROM (SELECT TRUNC(SYSDATE)-LEVEL+1 d FROM dual CONNECT BY LEVEL<=60) WHERE NOT EXISTS (SELECT 1 FROM ewu_class_session cs WHERE cs.section_id=v_section AND cs.session_date=d AND cs.session_type='Lecture');
 SELECT COUNT(*) INTO v_expected FROM ewu_enrollment WHERE section_id=v_section AND TRUNC(enrollment_date)<=v_day;
 DBMS_OUTPUT.PUT_LINE('BEFORE: new test session has 0 attendance rows; eligible students='||v_expected);
 INSERT INTO ewu_class_session(section_id,session_date,topic,session_type) VALUES(v_section,v_day,'ROLLBACK-ONLY report trigger test','Lecture') RETURNING session_id INTO v_session;
 SELECT COUNT(*) INTO v_actual FROM ewu_attendance WHERE session_id=v_session AND status='Absent';
 DBMS_OUTPUT.PUT_LINE('AFTER: session='||v_session||', default Absent rows='||v_actual);
 DBMS_OUTPUT.PUT_LINE(CASE WHEN v_actual=v_expected THEN 'PASS: one default row per eligible enrollment' ELSE 'FAIL: mismatch' END);
 ROLLBACK;
 SELECT COUNT(*) INTO v_restored FROM ewu_class_session WHERE session_id=v_session;
 DBMS_OUTPUT.PUT_LINE('RESTORED: test session rows='||v_restored);
EXCEPTION WHEN OTHERS THEN ROLLBACK; RAISE;
END;
/

-- violationTest
DECLARE
 PROCEDURE reject_test(p_name VARCHAR2,p_sql VARCHAR2) IS
 BEGIN
  SAVEPOINT rule_test;
  BEGIN EXECUTE IMMEDIATE p_sql; DBMS_OUTPUT.PUT_LINE(p_name||': FAIL - accepted');
  EXCEPTION WHEN OTHERS THEN DBMS_OUTPUT.PUT_LINE(p_name||': REJECTED '||SQLCODE||' '||SUBSTR(SQLERRM,1,150)); END;
  ROLLBACK TO rule_test;
 END;
BEGIN
 reject_test('Duplicate enrollment','INSERT INTO ewu_enrollment(student_id,section_id,enrollment_date) SELECT student_id,section_id,enrollment_date FROM ewu_enrollment FETCH FIRST 1 ROW ONLY');
 reject_test('Duplicate attendance','INSERT INTO ewu_attendance(session_id,student_id,status) SELECT session_id,student_id,status FROM ewu_attendance FETCH FIRST 1 ROW ONLY');
 reject_test('Removed status','UPDATE ewu_attendance SET status=''Excused'' WHERE attendance_id=(SELECT MIN(attendance_id) FROM ewu_attendance)');
 reject_test('Unenrolled student','INSERT INTO ewu_attendance(session_id,student_id,status) SELECT (SELECT MIN(session_id) FROM ewu_class_session),st.student_id,''Present'' FROM ewu_student st WHERE NOT EXISTS (SELECT 1 FROM ewu_enrollment e JOIN ewu_class_session cs ON cs.section_id=e.section_id WHERE e.student_id=st.student_id AND cs.session_id=(SELECT MIN(session_id) FROM ewu_class_session)) FETCH FIRST 1 ROW ONLY');
 ROLLBACK;
END;
/
