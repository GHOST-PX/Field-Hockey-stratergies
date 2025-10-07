-- PostgreSQL schema for Field Hockey Predictive Strategies
-- Table: environmental_data

CREATE TABLE IF NOT EXISTS environmental_data (
    id SERIAL PRIMARY KEY,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    temperature DOUBLE PRECISION,
    humidity DOUBLE PRECISION,
    precipitation_level DOUBLE PRECISION,
    surface_type VARCHAR(255),
    field_condition_score INTEGER CHECK (field_condition_score >= 1 AND field_condition_score <= 10)
);
