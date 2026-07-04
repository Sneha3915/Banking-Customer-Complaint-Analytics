CREATE TABLE complaints (
    complaint_id BIGINT,
    date_received DATE,
    product VARCHAR(255),
    sub_product VARCHAR(255),
    issue TEXT,
    sub_issue TEXT,
    company VARCHAR(255),
    state VARCHAR(50),
    zip_code VARCHAR(20),
    submitted_via VARCHAR(50),
    timely_response VARCHAR(10)
);