CREATE DATABASE product_integration_db;

USE product_integration_db;

SHOW DATABASES;

CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    external_id VARCHAR(100) NOT NULL UNIQUE,
    title VARCHAR(500) NOT NULL,
    authors TEXT,
    publisher VARCHAR(255),
    published_date VARCHAR(50),
    isbn VARCHAR(20),
    categories TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP
);

DESCRIBE books;


USE product_integration_db;

CREATE TABLE integration_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    search_query VARCHAR(255),
    total_fetched INT DEFAULT 0,
    inserted INT DEFAULT 0,
    updated INT DEFAULT 0,
    rejected INT DEFAULT 0,
    status VARCHAR(50),
    error_message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);