CREATE database banking_analytics;
use banking_analytics;

CREATE TABLE complaints (
    complaint_id BIGINT,
    date_received DATE,
    product VARCHAR(150),
    sub_product VARCHAR(150),
    issue VARCHAR(255),
    sub_issue VARCHAR(255),
    consumer_complaint_narrative TEXT,
    company_public_response TEXT,
    company VARCHAR(255),
    state VARCHAR(20),
    zip_code VARCHAR(20),
    tags VARCHAR(255),
    submitted_via VARCHAR(50),
    date_sent_to_company DATE,
    company_response_to_consumer VARCHAR(255),
    timely_response VARCHAR(10)
);

USE banking_analytics;

SELECT COUNT(*) AS total_records
FROM complaints;

SELECT
    product,
    COUNT(*) AS total_complaints
FROM complaints
GROUP BY product
ORDER BY total_complaints DESC
LIMIT 10;

SELECT
    company,
    COUNT(*) AS total_complaints
FROM complaints
GROUP BY company
ORDER BY total_complaints DESC
LIMIT 10;

SELECT
    state,
    COUNT(*) AS total_complaints
FROM complaints
GROUP BY state
ORDER BY total_complaints DESC
LIMIT 10;

SELECT
    timely_response,
    COUNT(*) AS total
FROM complaints
GROUP BY timely_response;


