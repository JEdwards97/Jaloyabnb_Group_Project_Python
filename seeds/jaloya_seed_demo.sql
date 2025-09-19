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

-- Add users
INSERT INTO users (name, email, dob, phone, password_hash) VALUES 
('Tim', 'tim_telham@gmail.com', '1997-03-22', '01234567890', NULL),
('Brian', 'brianbogart@gmail.com', '2001-11-13', '01234567891', NULL),
('Isabelle', 'isabelletina@gmail.com', '2000-11-30', '01234567892', NULL),
('Alice', 'alice.w@gmail.com', '1995-05-15', '01234567893', NULL),
('John', 'johnsmith@gmail.com', '1988-08-23', '01234567894', NULL),
('Mary', 'maryjones@gmail.com', '1992-01-10', '01234567895', NULL),
('David', 'davidp@gmail.com', '1990-12-02', '01234567896', NULL),
('Sophie', 'sophie.k@gmail.com', '1999-04-19', '01234567897', NULL);

-- Add spaces (10 more)
INSERT INTO spaces (name, description, price, available_from, available_until, location, user_id) VALUES
('2 bedroom cottage', 'nice 2 bedroom cottage', 125.00, '2025-09-19', '2025-09-21', 'Sheffield', 1),
('1 bedroom apartment', 'nice 1 bedroom apartment', 85.00, '2025-10-11', '2025-10-15', 'Leeds', 1),
('Luxury penthouse', 'stunning city views', 350.00, '2025-09-25', '2025-09-30', 'London', 4),
('Cozy studio', 'perfect for solo travelers', 60.00, '2025-09-20', '2025-09-25', 'Manchester', 5),
('Beachside villa', 'walk to the beach', 400.00, '2025-09-22', '2025-10-05', 'Brighton', 6),
('Mountain cabin', 'peaceful and secluded', 150.00, '2025-10-01', '2025-10-10', 'Lake District', 7),
('Country farmhouse', 'spacious with garden', 200.00, '2025-09-28', '2025-10-05', 'Yorkshire', 8),
('City center flat', 'close to all attractions', 120.00, '2025-09-21', '2025-09-28', 'Bristol', 4),
('Charming loft', 'artsy vibe', 180.00, '2025-10-05', '2025-10-12', 'Edinburgh', 5),
('Modern apartment', 'great for families', 160.00, '2025-09-23', '2025-09-30', 'Glasgow', 6),
('Seaside bungalow', 'sunset views', 220.00, '2025-09-25', '2025-10-02', 'Cornwall', 7),
('Historic townhouse', 'lots of character', 190.00, '2025-10-01', '2025-10-08', 'Bath', 8),
('Riverside cabin', 'quiet retreat', 140.00, '2025-09-20', '2025-09-27', 'Cambridge', 4);

-- Add bookings
INSERT INTO bookings (space_id, user_id, booking_date, is_confirmed) VALUES
(2, 1, '2025-09-20', FALSE),
(2, 3, '2025-09-21', FALSE),
(3, 5, '2025-09-26', TRUE),
(4, 6, '2025-09-22', TRUE),
(5, 7, '2025-09-25', FALSE),
(6, 8, '2025-10-02', TRUE),
(7, 1, '2025-09-29', FALSE),
(8, 2, '2025-09-23', TRUE),
(9, 3, '2025-10-06', TRUE),
(10, 4, '2025-09-24', FALSE),
(11, 5, '2025-09-26', TRUE),
(12, 6, '2025-10-03', FALSE),
(13, 7, '2025-09-21', TRUE);
