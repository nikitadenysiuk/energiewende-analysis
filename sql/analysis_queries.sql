SELECT
    year,
    SUM(wind_solar) AS res_generation,
    SUM(consumption) AS total_consumption,
    SUM(wind_solar) * 100.0 / SUM(consumption) AS res_share_pct
FROM energy
WHERE year >= 2012
GROUP BY year
ORDER BY year;



SELECT
    EXTRACT(MONTH FROM date) AS month,
    AVG(wind) AS avg_wind,
    AVG(solar) AS avg_solar
FROM energy
WHERE year >= 2012
GROUP BY EXTRACT(MONTH FROM date)
ORDER BY month;

SELECT
    CASE
        WHEN EXTRACT(DOW FROM date) IN (0, 6) THEN 'Weekend'
        ELSE 'Weekday'
    END AS day_type,
    AVG(consumption) AS avg_consumption
FROM energy
GROUP BY day_type
ORDER BY day_type;

