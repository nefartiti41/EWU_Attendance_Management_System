# Session roster configuration

Page 14: original all-session report retained with server-side condition Never. Static Content region contains EWU_Session_Roster.html. Ajax Callback EWU_ROSTER executes: begin ewu_roster_api; end; . Page requires existing APEX account authentication.

Page 15: status list contains Present, Absent, Late; REMARKS field label Reason.
Pages 16 and 17: EXCUSED_COUNT compatibility column is Hidden. Page 18: REMARKS heading Reason. Page 19: historical unsupported audit statuses display as Legacy status; raw audit values are preserved.

Database: removed-status rows migrated to Absent with their prior reason preserved, or a migration explanation. Only three statuses are accepted by the new check constraint. Attendance percentage is 100 * (Present + Late) / eligible sessions. The deprecated excused_count view field is zero for backwards compatibility and hidden in the UI.

AJAX saving validates authentication, supported status, reason length <=250, selected session, eligible enrollment/date and original status/reason for optimistic concurrency. Updates only one attendance_id and session_id; status audit trigger remains active. Errors retain the row and show a message.
