

USE quiz_db;

CREATE TABLE questions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    question VARCHAR(255) NOT NULL,
    option1 VARCHAR(100) NOT NULL,
    option2 VARCHAR(100) NOT NULL,
    option3 VARCHAR(100) NOT NULL,
    option4 VARCHAR(100) NOT NULL,
    correct_option INT NOT NULL
);

-- Sample Questions
INSERT INTO questions (question, option1, option2, option3, option4, correct_option) VALUES
('What is Python?', 'Programming Language', 'Operating System', 'Database', 'Browser', 1),
('What is MySQL used for?', 'Designing', 'Database Management', 'Networking', 'Editing', 2),
('What is the full form of HTML?', 'HyperText Markup Language', 'HighText Machine Language', 'HyperText Marking', 'Hyper Tool', 1);
