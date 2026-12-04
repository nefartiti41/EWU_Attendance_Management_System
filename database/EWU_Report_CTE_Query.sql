-- Added query for guideline category E; execution pending.
WITH section_totals AS (
    SELECT section_id,
           SUM(present_count + late_count) AS attended,
           SUM(total_sessions) AS eligible
    FROM ewu_attendance_summary
    GROUP BY section_id
), section_rates AS (
    SELECT section_id,
           ROUND(100 * attended / NULLIF(eligible, 0), 2) AS attendance_pct
    FROM section_totals
)
SELECT section_id, attendance_pct,
       DENSE_RANK() OVER (
           ORDER BY attendance_pct DESC NULLS LAST
       ) AS section_rank
FROM section_rates
ORDER BY section_rank, section_id;
