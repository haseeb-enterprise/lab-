-- How many devices are in each status?
SELECT status, COUNT(*) AS device_count FROM devices GROUP BY status ORDER BY device_count DESC, status;

-- Which desktops can staff use now?
SELECT device_id, status, assigned_to FROM devices WHERE device_type = 'Desktop' AND status IN ('Active','Spare') ORDER BY device_id;

-- Which devices are assigned to Lab A or Lab B?
SELECT assigned_to, device_id, device_type, status FROM devices WHERE assigned_to IN ('Lab A','Lab B') ORDER BY assigned_to, device_id;
