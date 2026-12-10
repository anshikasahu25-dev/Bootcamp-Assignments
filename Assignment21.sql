
CREATE TABLE books (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(100)
);

CREATE TABLE members (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE loans (
    member_id INT,
    book_id INT
);