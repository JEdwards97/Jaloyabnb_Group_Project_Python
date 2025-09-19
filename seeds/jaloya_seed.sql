-- The job of this file is to reset all of our important database tables.
-- And add any data that is needed for the tests to run.
-- This is so that our tests, and application, are always operating from a fresh
-- database state, and that tests don't interfere with each other.

-- First, we must delete (drop) all our tables
DROP TABLE IF EXISTS bookings;
DROP SEQUENCE IF EXISTS bookings_id_seq;
DROP TABLE IF EXISTS spaces;
DROP SEQUENCE IF EXISTS spaces_id_seq;
DROP TABLE IF EXISTS users;
DROP SEQUENCE IF EXISTS users_id_seq;

-- Then, we recreate them
CREATE SEQUENCE IF NOT EXISTS users_id_seq;
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255),
    dob DATE,
    phone VARCHAR(255),
    password_hash BYTEA
);

CREATE SEQUENCE IF NOT EXISTS spaces_id_seq;
CREATE TABLE spaces (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    description VARCHAR(255),
    price DECIMAL(10, 2),
    available_from DATE, 
    available_until DATE, 
    location VARCHAR(255),
    user_id INTEGER, CONSTRAINT fk_user FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE SEQUENCE IF NOT EXISTS bookings_id_seq;
CREATE TABLE bookings (
    id SERIAL PRIMARY KEY,
    space_id INTEGER, CONSTRAINT fk_space FOREIGN KEY(space_id) REFERENCES spaces(id) ON DELETE CASCADE,
    user_id INTEGER, CONSTRAINT fk_user FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
    booking_date DATE,
    is_confirmed BOOLEAN
);


-- Finally, we add any records that are needed for the tests to run
INSERT INTO users (name, email, dob, phone, password_hash) VALUES ('Jack', 'jedwards@gmail.com', '1997-03-22', '01234567890', NULL);
INSERT INTO users (name, email, dob, phone, password_hash) VALUES ('Yanis', 'yaityounes@gmail.com', '2001-11-13', '01234567891',  NULL);
INSERT INTO users (name, email, dob, phone, password_hash) VALUES ('Lorik', 'lhaxhija@gmail.com', '2000-11-30', '01234567892',  NULL);

INSERT INTO spaces (name,description, price, available_from, available_until, location, user_id) VALUES ('2 bedroom cottage', 'nice 2 bedroom cottage', 125.00, '2025-09-19', '2025-09-21', 'Sheffield',1);
INSERT INTO spaces (name,description, price, available_from, available_until, location, user_id) VALUES ('1 bedroom apartment', 'nice 1 bedroom apartment', 85.00, '2025-10-11', '2025-10-15', 'Leeds', 1);

INSERT INTO bookings (space_id, user_id, booking_date, is_confirmed) VALUES (2, 1, '2025-09-20', False);
INSERT INTO bookings (space_id, user_id, booking_date, is_confirmed) VALUES (2, 3, '2025-09-21', False);

