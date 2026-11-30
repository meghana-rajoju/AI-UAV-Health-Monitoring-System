CREATE TABLE drones (

    drone_id VARCHAR(20) PRIMARY KEY,

    drone_name VARCHAR(50),

    status VARCHAR(20)

);

CREATE TABLE flights (

    flight_id SERIAL PRIMARY KEY,

    drone_id VARCHAR(20),

    mission_id VARCHAR(20),

    flight_timestamp TIMESTAMP,

    altitude_m FLOAT,

    battery_level_pct FLOAT,

    power_consumption_watts FLOAT,

    flight_time_s FLOAT,

    mission_type VARCHAR(50),

    weather_condition VARCHAR(50),

    region_type VARCHAR(50),

    FOREIGN KEY (drone_id)
    REFERENCES drones(drone_id)

);

CREATE TABLE health_metrics (

    health_id SERIAL PRIMARY KEY,

    flight_id INT,

    health_score FLOAT,

    risk_level VARCHAR(20),

    alert_level VARCHAR(20),

    maintenance_suggestion TEXT,

    anomaly_status VARCHAR(20),

    FOREIGN KEY (flight_id)
    REFERENCES flights(flight_id)

);

CREATE TABLE motor_metrics (

    motor_id SERIAL PRIMARY KEY,

    motor_speed FLOAT,

    stator_winding FLOAT,

    stator_tooth FLOAT,

    stator_yoke FLOAT,

    coolant FLOAT,

    ambient FLOAT,

    torque FLOAT,

    profile_id INT

);

CREATE TABLE alerts (

    alert_id SERIAL PRIMARY KEY,

    flight_id INT,

    alert_level VARCHAR(20),

    alert_message TEXT,

    created_at TIMESTAMP,

    FOREIGN KEY (flight_id)
    REFERENCES flights(flight_id)

);
