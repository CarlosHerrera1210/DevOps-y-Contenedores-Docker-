CREATE TABLE IF NOT EXISTS productos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nombre VARCHAR(80) NOT NULL,
  categoria VARCHAR(60) NOT NULL,
  stock INT NOT NULL,
  estado VARCHAR(30) NOT NULL
);

CREATE TABLE IF NOT EXISTS ordenes (
  id INT AUTO_INCREMENT PRIMARY KEY,
  cliente VARCHAR(80) NOT NULL,
  producto VARCHAR(80) NOT NULL,
  cantidad INT NOT NULL,
  estado VARCHAR(30) NOT NULL
);

INSERT INTO productos (nombre, categoria, stock, estado) VALUES
('Bolsa plastica industrial', 'Empaque', 1200, 'Disponible'),
('Empaque adhesivo personalizado', 'Adhesivos', 640, 'Disponible'),
('Rollo plastico reciclado', 'Materia prima', 430, 'Revision'),
('Lamina termoencogible', 'Produccion', 860, 'Disponible');

INSERT INTO ordenes (cliente, producto, cantidad, estado) VALUES
('Cliente Norte', 'Bolsa plastica industrial', 250, 'Despacho'),
('Distribuidora Andina', 'Lamina termoencogible', 120, 'Produccion'),
('Aliado Ambiental', 'Rollo plastico reciclado', 80, 'Pendiente');
