create database olympic_2020;
use olympic_2020;

create table athletes (
name varchar (20),
athlete_id int primary key,
gender varchar (10),
birth_date date,
country varchar (30),
country_code varchar (3),
discipline  varchar (30),
discipline_code varchar (3)
);

create table coaches (
name varchar (20),
gender varchar (10),
birth_date date,
country_code varchar (3),
discipline varchar (20),
function_name varchar (20)
);

DROP TABLE IF EXISTS medal_type;

CREATE TABLE medal_type (
    medal_type VARCHAR(20),
    medal_code INT,
    athlete_name VARCHAR(50),
    athlete_id INT,
    athlete_sex VARCHAR(10),
    country_code VARCHAR(3),
    discipline_code VARCHAR(5),
    event VARCHAR(100),
    country VARCHAR(50),
    discipline VARCHAR(50),
    FOREIGN KEY (athlete_id) REFERENCES athletes(athlete_id)
);


create table medals_total (
Rank_id int,
Country_Code varchar (3),
Gold_Medal int,
Silver_Medal int,
Bronze_Medal int,
total int,
Country varchar (25)
);

create table technical_officials (
name varchar (50),
gender varchar (10),
birth_date date,
country varchar (15),
discipline varchar (15),
function_name varchar (25)
);

SET GLOBAL local_infile = 1;

SHOW GLOBAL VARIABLES LIKE 'local_infile';

SET GLOBAL mysqlx_local_infile = 1;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/athletes.csv'
ignore
INTO TABLE athletes
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/coaches.csv'
ignore
INTO TABLE coaches
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

SHOW TABLES;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/medal_type.csv'
ignore
INTO TABLE medal_type
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/medals_total.csv'
ignore
INTO TABLE medals_total
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/technical_officials.csv'
ignore
INTO TABLE technical_officials
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

SELECT * FROM athletes;

SELECT name, country FROM athletes;

SELECT name, country
FROM athletes
WHERE gender = 'Female';

SELECT COUNT(*) AS total_athletes FROM athletes;

SELECT name, birth_date
FROM athletes
WHERE birth_date > '1980-01-01';

SELECT country, COUNT(*) AS athlete_count
FROM athletes
GROUP BY country
ORDER BY athlete_count DESC;

SELECT discipline, COUNT(*) AS total
FROM athletes
GROUP BY discipline;

SELECT Country, SUM(Gold_Medal) AS Gold, SUM(Silver_Medal) AS Silver, SUM(Bronze_Medal) AS Bronze
FROM medals_total
GROUP BY Country
ORDER BY Gold DESC;

SELECT country, AVG(TIMESTAMPDIFF(YEAR, birth_date, CURDATE())) AS avg_age
FROM athletes
GROUP BY country;

SELECT a.name, a.country, m.medal_type
FROM athletes a
JOIN medal_type m ON a.athlete_id = m.athlete_id;

SELECT a.name AS athlete, a.discipline, c.name AS coach, c.function_name
FROM athletes a
LEFT JOIN coaches c
ON a.discipline_code = c.discipline;

SELECT m.athlete_name, COUNT(m.medal_type) AS total_medals
FROM medal_type m
GROUP BY m.athlete_name
ORDER BY total_medals DESC;

SELECT athlete_name, COUNT(*) AS total_medals
FROM medal_type
GROUP BY athlete_name
ORDER BY total_medals DESC
LIMIT 5;

SELECT country, COUNT(*) AS athlete_count
FROM athletes
GROUP BY country
HAVING COUNT(*) > 50;

SELECT Country, 
       (Gold_Medal + Silver_Medal + Bronze_Medal) AS total,
       ((Gold_Medal + Silver_Medal + Bronze_Medal) * 100 / 
        (SELECT SUM(Gold_Medal + Silver_Medal + Bronze_Medal) FROM medals_total)) AS pct_of_total
FROM medals_total
ORDER BY pct_of_total DESC;

SELECT Country,
       (Gold_Medal*3 + Silver_Medal*2 + Bronze_Medal*1) AS weighted_score
FROM medals_total
ORDER BY weighted_score DESC;

SELECT athlete_id, name, COUNT(DISTINCT discipline_code) AS num_disciplines
FROM athletes
GROUP BY athlete_id
HAVING num_disciplines > 1;

SELECT athlete_name, COUNT(DISTINCT event) AS unique_events
FROM medal_type
GROUP BY athlete_name
HAVING unique_events > 1;

TRUNCATE TABLE athletes;
SHOW DATABASES;