-- Seed 25 students for the student_performance_dev database.
-- Run this in pgAdmin after `uvicorn` has started once (so the `students` table exists).
-- `owner` is set to 1 — make sure a user with id=1 exists, or change it.

INSERT INTO students (
    name, school, sex, age, address, famsize, "Pstatus",
    "Medu", "Fedu", "Mjob", "Fjob", reason, guardian,
    traveltime, studytime, failures,
    schoolsup, famsup, paid, activities, nursery, higher, internet, romantic,
    famrel, freetime, goout, "Dalc", "Walc", health, absences,
    "G1", "G2", "G3",
    owner, created_at, updated_at
) VALUES
('Alice Smith',      'GP', 'F', 18, 'U', 'GT3', 'A', 4, 4, 'at_home',  'teacher',  'course',     'mother', 2, 2, 0, 'yes', 'no',  'no',  'no',  'yes', 'yes', 'no',  'no',  4, 3, 4, 1, 1, 3,  6, 5,  6,  6,  1, NOW(), NOW()),
('Bob Jones',        'GP', 'M', 17, 'U', 'GT3', 'T', 1, 1, 'at_home',  'other',    'course',     'father', 1, 2, 0, 'no',  'yes', 'no',  'no',  'no',  'yes', 'yes', 'no',  5, 3, 3, 1, 1, 3,  4, 5,  5,  6,  1, NOW(), NOW()),
('Charlie Brown',    'GP', 'M', 15, 'U', 'LE3', 'T', 1, 1, 'at_home',  'other',    'other',      'mother', 1, 2, 3, 'yes', 'no',  'yes', 'no',  'yes', 'yes', 'yes', 'no',  4, 3, 2, 2, 3, 3, 10, 7,  8, 10,  1, NOW(), NOW()),
('Diana Prince',     'GP', 'F', 15, 'U', 'GT3', 'T', 4, 2, 'health',   'services', 'home',       'mother', 1, 3, 0, 'no',  'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 3, 2, 2, 1, 1, 5,  2, 15, 14, 15,  1, NOW(), NOW()),
('Evan Wright',      'GP', 'M', 16, 'U', 'GT3', 'T', 3, 3, 'other',    'other',    'home',       'father', 1, 2, 0, 'no',  'yes', 'yes', 'no',  'yes', 'yes', 'no',  'no',  4, 3, 2, 1, 2, 5,  4, 6, 10, 10,  1, NOW(), NOW()),
('Fiona Gallagher',  'GP', 'F', 16, 'U', 'LE3', 'T', 4, 3, 'services', 'other',    'reputation', 'mother', 1, 2, 0, 'yes', 'yes', 'no',  'yes', 'yes', 'yes', 'yes', 'no',  5, 4, 2, 1, 2, 5, 10, 15, 15, 15,  1, NOW(), NOW()),
('George Martin',    'GP', 'M', 16, 'U', 'LE3', 'T', 2, 2, 'other',    'other',    'home',       'mother', 1, 2, 0, 'no',  'no',  'no',  'no',  'yes', 'yes', 'yes', 'no',  4, 4, 4, 1, 1, 3,  0, 12, 12, 11,  1, NOW(), NOW()),
('Helen Ross',       'GP', 'F', 17, 'U', 'GT3', 'A', 4, 4, 'other',    'teacher',  'home',       'mother', 2, 2, 0, 'yes', 'yes', 'no',  'no',  'yes', 'yes', 'yes', 'no',  4, 1, 4, 1, 1, 1,  6, 6, 10, 11,  1, NOW(), NOW()),
('Ian Walker',       'GP', 'M', 15, 'U', 'LE3', 'A', 3, 2, 'services', 'other',    'home',       'mother', 1, 2, 0, 'no',  'yes', 'yes', 'no',  'yes', 'yes', 'yes', 'no',  4, 2, 2, 1, 1, 1,  0, 16, 18, 19,  1, NOW(), NOW()),
('Julia Hart',       'GP', 'F', 15, 'U', 'GT3', 'T', 3, 4, 'other',    'other',    'home',       'mother', 1, 2, 0, 'no',  'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 'no',  5, 5, 1, 1, 1, 5,  0, 14, 15, 15,  1, NOW(), NOW()),
('Kyle Parker',      'MS', 'M', 18, 'R', 'LE3', 'T', 3, 3, 'other',    'services', 'course',     'mother', 1, 2, 0, 'no',  'no',  'no',  'no',  'no',  'yes', 'yes', 'no',  4, 3, 4, 3, 5, 5, 16, 11, 13, 13,  1, NOW(), NOW()),
('Lily Stone',       'MS', 'F', 18, 'U', 'GT3', 'T', 2, 1, 'services', 'services', 'course',     'mother', 3, 1, 0, 'no',  'yes', 'no',  'no',  'yes', 'yes', 'no',  'yes', 5, 3, 2, 1, 1, 4,  4,  6,  5,  0,  1, NOW(), NOW()),
('Mason Lee',        'MS', 'M', 17, 'U', 'GT3', 'T', 2, 2, 'other',    'other',    'course',     'mother', 1, 1, 0, 'no',  'yes', 'no',  'yes', 'yes', 'yes', 'yes', 'no',  4, 5, 5, 2, 4, 5,  2, 10, 11, 10,  1, NOW(), NOW()),
('Nina Patel',       'MS', 'F', 16, 'U', 'GT3', 'T', 4, 4, 'health',   'health',   'reputation', 'father', 1, 3, 0, 'no',  'no',  'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 4, 4, 3, 1, 1, 5,  0, 17, 18, 18,  1, NOW(), NOW()),
('Oscar Reed',       'MS', 'M', 19, 'R', 'GT3', 'T', 1, 1, 'at_home',  'other',    'course',     'other',  3, 2, 3, 'no',  'yes', 'no',  'no',  'yes', 'no',  'no',  'yes', 3, 4, 3, 2, 3, 5, 12,  8,  6,  0,  1, NOW(), NOW()),
('Paula Nguyen',     'MS', 'F', 17, 'U', 'GT3', 'T', 3, 2, 'services', 'other',    'reputation', 'mother', 1, 2, 0, 'yes', 'yes', 'no',  'yes', 'yes', 'yes', 'yes', 'no',  4, 3, 3, 1, 2, 5,  2, 13, 13, 14,  1, NOW(), NOW()),
('Quinn Foster',     'GP', 'M', 16, 'U', 'GT3', 'A', 4, 3, 'services', 'teacher',  'reputation', 'mother', 1, 2, 0, 'no',  'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 'no',  5, 3, 2, 1, 2, 3,  4, 12, 13, 13,  1, NOW(), NOW()),
('Rita Alvarez',     'GP', 'F', 15, 'U', 'LE3', 'T', 2, 2, 'other',    'services', 'course',     'father', 1, 3, 0, 'yes', 'no',  'no',  'no',  'yes', 'yes', 'yes', 'no',  4, 3, 2, 1, 1, 4,  0, 10, 10, 11,  1, NOW(), NOW()),
('Sam Taylor',       'GP', 'M', 17, 'R', 'GT3', 'T', 2, 1, 'at_home',  'other',    'other',      'father', 2, 1, 2, 'no',  'no',  'yes', 'no',  'yes', 'yes', 'no',  'yes', 3, 5, 5, 3, 4, 4, 14,  5,  7,  5,  1, NOW(), NOW()),
('Tina Brooks',      'MS', 'F', 16, 'U', 'LE3', 'A', 4, 4, 'teacher',  'teacher',  'reputation', 'mother', 1, 4, 0, 'no',  'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 'no',  5, 2, 2, 1, 1, 4,  0, 18, 19, 19,  1, NOW(), NOW()),
('Uma Khan',         'MS', 'F', 18, 'U', 'GT3', 'T', 3, 3, 'services', 'services', 'course',     'mother', 2, 2, 0, 'no',  'no',  'no',  'yes', 'yes', 'yes', 'yes', 'yes', 4, 4, 4, 2, 3, 5,  6, 11, 12, 12,  1, NOW(), NOW()),
('Victor Chen',      'MS', 'M', 20, 'R', 'LE3', 'A', 1, 1, 'at_home',  'other',    'other',      'other',  4, 1, 4, 'no',  'yes', 'no',  'no',  'no',  'no',  'no',  'no',  3, 5, 5, 4, 5, 3, 20,  4,  5,  0,  1, NOW(), NOW()),
('Wendy Lopez',      'GP', 'F', 15, 'U', 'GT3', 'T', 4, 3, 'health',   'services', 'home',       'mother', 1, 3, 0, 'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 'no',  5, 3, 2, 1, 1, 5,  2, 14, 14, 15,  1, NOW(), NOW()),
('Xavier Diaz',      'GP', 'M', 16, 'U', 'GT3', 'T', 3, 3, 'other',    'teacher',  'reputation', 'father', 1, 2, 0, 'no',  'yes', 'no',  'yes', 'yes', 'yes', 'yes', 'yes', 4, 4, 3, 2, 3, 4,  4,  9, 10, 11,  1, NOW(), NOW()),
('Yara Okonkwo',     'MS', 'F', 17, 'U', 'GT3', 'T', 4, 4, 'teacher',  'health',   'reputation', 'mother', 1, 3, 0, 'no',  'yes', 'yes', 'yes', 'yes', 'yes', 'yes', 'no',  5, 2, 2, 1, 1, 5,  0, 16, 17, 17,  1, NOW(), NOW());

-- Verify
SELECT id, name, school, sex, age, absences, "G3" FROM students ORDER BY id;
