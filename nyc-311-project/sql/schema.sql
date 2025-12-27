CREATE TABLE IF NOT EXISTS service_requests (
    id BIGSERIAL PRIMARY KEY,
    complaint_type TEXT,
    descriptor TEXT,
    created_date TIMESTAMP,
    closed_date TIMESTAMP,
    status TEXT,
    borough TEXT,
    zip_code TEXT,
    latitude NUMERIC,
    longitude NUMERIC,
    agency TEXT
);

CREATE INDEX idx_complaint_type ON service_requests(complaint_type);
CREATE INDEX idx_created_date ON service_requests(created_date);
CREATE INDEX idx_borough ON service_requests(borough);
