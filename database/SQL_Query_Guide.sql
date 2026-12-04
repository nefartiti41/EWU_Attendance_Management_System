-- EWU Attendance Management System: read-only query examples
-- Run each SELECT separately in APEX SQL Commands, or all in SQL Scripts.
-- Physical STUDENT_NO is the displayed Student ID. REMARKS is displayed as Reason.

-- 1. Students ordered by displayed Student ID
SELECT student_no AS student_id, student_name, email
FROM ewu_student
ORDER BY student_no;

-- 2. Faculty, courses, sections and rooms (INNER JOIN)
SELECT f.faculty_name, c.course_code, c.course_name,
       s.section_no, s.semester, s.room
FROM ewu_faculty f
JOIN ewu_section s ON s.faculty_id = f.faculty_id
JOIN ewu_course c ON c.course_id = s.course_id
ORDER BY f.faculty_name, c.course_code, s.section_no;

-- 3. Students enrolled in Database Systems
SELECT st.student_no AS student_id, st.student_name,
       c.course_code, s.section_no, s.room
FROM ewu_student st
JOIN ewu_enrollment e ON e.student_id = st.student_id
JOIN ewu_section s ON s.section_id = e.section_id
JOIN ewu_course c ON c.course_id = s.course_id
WHERE c.course_code = 'CSE302'
ORDER BY s.section_no, st.student_no;

-- 4. Attendance sheet with Reason
SELECT st.student_no AS student_id, st.student_name, c.course_code,
       s.section_no, cs.session_date, a.status, a.remarks AS reason
FROM ewu_attendance a
JOIN ewu_student st ON st.student_id = a.student_id
JOIN ewu_class_session cs ON cs.session_id = a.session_id
JOIN ewu_section s ON s.section_id = cs.section_id
JOIN ewu_course c ON c.course_id = s.course_id
ORDER BY cs.session_date DESC, c.course_code, st.student_no;

-- 5. Include courses with no sections (LEFT JOIN)
SELECT c.course_code, c.course_name, COUNT(s.section_id) AS section_count
FROM ewu_course c
LEFT JOIN ewu_section s ON s.course_id = c.course_id
GROUP BY c.course_id, c.course_code, c.course_name
ORDER BY c.course_code;

-- 6. Enrollment counts (GROUP BY)
SELECT s.section_id, c.course_code, s.section_no,
       COUNT(e.enrollment_id) AS student_count
FROM ewu_section s
JOIN ewu_course c ON c.course_id = s.course_id
LEFT JOIN ewu_enrollment e ON e.section_id = s.section_id
GROUP BY s.section_id, c.course_code, s.section_no
ORDER BY student_count DESC, c.course_code;

-- 7. Sections with at least 10 students (HAVING)
SELECT section_id, COUNT(*) AS student_count
FROM ewu_enrollment
GROUP BY section_id
HAVING COUNT(*) >= 10
ORDER BY student_count DESC;

-- 8. Total attendance records per status
SELECT status, COUNT(*) AS record_count
FROM ewu_attendance
GROUP BY status
ORDER BY CASE status WHEN 'Present' THEN 1 WHEN 'Absent' THEN 2 ELSE 3 END;

-- 9. Attendance percentage, highest first; NULL is no eligible sessions
SELECT student_no AS student_id, student_name, course_code,
       section_no, total_sessions, present_count, late_count,
       absent_count, attendance_pct
FROM ewu_attendance_summary
ORDER BY attendance_pct DESC NULLS LAST, student_no;

-- 10. Low attendance alerts
SELECT student_no AS student_id, student_name, course_code,
       section_no, attendance_pct, risk_level
FROM ewu_at_risk
ORDER BY attendance_pct, student_no;

-- 11. Courses without any sections (NOT EXISTS)
SELECT c.course_code, c.course_name
FROM ewu_course c
WHERE NOT EXISTS (
    SELECT 1 FROM ewu_section s WHERE s.course_id = c.course_id
)
ORDER BY c.course_code;

-- 12. Latest status changes
SELECT attendance_id, old_status, new_status, changed_by, changed_at
FROM ewu_attendance_audit
ORDER BY changed_at DESC, audit_id DESC;

-- 13. Fractional course credits
SELECT course_code, course_name, credit
FROM ewu_course
WHERE credit <> TRUNC(credit)
ORDER BY course_code;

-- 14. Duplicate attendance detection: expected no rows
SELECT session_id, student_id, COUNT(*) AS duplicate_count
FROM ewu_attendance
GROUP BY session_id, student_id
HAVING COUNT(*) > 1;

-- 15. Invalid database objects: expected no rows
SELECT object_name, object_type, status
FROM user_objects
WHERE object_name LIKE 'EWU_%' AND status <> 'VALID'
ORDER BY object_type, object_name;
