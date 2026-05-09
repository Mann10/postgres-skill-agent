CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    signup_date DATE NOT NULL,
    role VARCHAR(50) DEFAULT 'attendee'
);

CREATE TABLE IF NOT EXISTS sessions (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    speaker_name VARCHAR(100) NOT NULL,
    session_date DATE NOT NULL,
    room VARCHAR(50),
    type VARCHAR(50) CHECK (type IN ('keynote', 'workshop', 'talk', 'lightning'))
);

-- Dummy users
INSERT INTO users (name, email, signup_date, role) VALUES
('Alice Johnson', 'alice@gmail.com', '2026-01-15', 'speaker'),
('Bob Smith', 'bob.smith@yahoo.com', '2026-02-20', 'attendee'),
('Charlie Davis', 'charlie@gmail.com', '2026-03-10', 'attendee'),
('Diana Prince', 'diana@themyscira.org', '2026-01-05', 'speaker'),
('Evan Wright', 'evan.wright@GMAIL.COM', '2026-04-01', 'attendee'),
('Fiona Gallagher', 'fiona@outlook.co.uk', '2026-02-28', 'attendee');

-- Dummy sessions
INSERT INTO sessions (title, speaker_name, session_date, room, type) VALUES
('Playground in Prod', 'Samuel Colvin', '2026-04-08', 'Westminster', 'workshop'),
('Agentic Search Patterns', 'Alice Johnson', '2026-04-08', 'Hall A', 'talk'),
('Vector DBs in Production', 'Diana Prince', '2026-04-09', 'Hall B', 'keynote'),
('Lightning Talks Round 1', 'Various Speakers', '2026-04-09', 'Room 3', 'lightning');