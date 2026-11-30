SELECT COUNT(DISTINCT drone_id)
FROM flights;

SELECT AVG(battery_level_pct)
FROM flights;

SELECT
    mission_type,
    COUNT(*)
FROM flights
GROUP BY mission_type;

SELECT
    weather_condition,
    COUNT(*)
FROM flights
GROUP BY weather_condition;

SELECT *
FROM health_metrics
WHERE risk_level = 'High';

SELECT *
FROM alerts
WHERE alert_level = 'Critical';

