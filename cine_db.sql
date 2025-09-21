CREATE DATABASE IF NOT EXISTS cine_db;
USE cine_db;

CREATE TABLE tickets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente VARCHAR(100) NOT NULL,
    pelicula VARCHAR(100) NOT NULL,
    fecha DATE NOT NULL,
    estado ENUM('Activo', 'Cancelado') DEFAULT 'Activo'
);
