-- most common issue types in NYC 311 service requests
SELECT complaint_type, COUNT(*) total
FROM service_requests
GROUP BY complaint_type
ORDER BY total DESC
LIMIT 10;

--average resoultion time 
SELECT
    complaint_type,
    AVG(closed_date - created_date) AS avg_resolution
FROM service_requests
WHERE closed_date IS NOT NULL
GROUP BY complaint_type
ORDER BY avg_resolution DESC;

--Worst-performing boroughs
SELECT
    borough,
    AVG(closed_date - created_date) AS avg_time
FROM service_requests
WHERE closed_date IS NOT NULL
GROUP BY borough
ORDER BY avg_time DESC;

