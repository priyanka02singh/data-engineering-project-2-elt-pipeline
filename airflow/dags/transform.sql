DROP TABLE IF EXISTS clean_users; 

CREATE TABLE clean_users AS 
SELECT
    id, 
    name, 
    LOWER(email) AS email
FROM raw_users;
