-- Admin user (skip if exists)
INSERT IGNORE INTO users (username, password_hash, role) VALUES ('admin', '$2b$12$VfSIaL4l8fOGHuU2sY9NIOeKunVrBHPvtON5.6rSB62HCDN2r4.dq', 'admin');

INSERT INTO categories (name, description) VALUES
('Électronique', 'Produits électroniques et gadgets'),
('Vêtements', 'Vêtements et accessoires'),
('Alimentation', 'Produits alimentaires');

INSERT INTO products (name, category_id, purchase_price, sale_price, min_stock, current_stock) VALUES
('Ordinateur Portable', 1, 50000, 65000, 2, 5),
('Smartphone', 1, 30000, 40000, 3, 10),
('T-shirt', 2, 2000, 3500, 5, 20),
('Jean', 2, 5000, 8000, 3, 15),
('Riz 1kg', 3, 800, 1200, 10, 50),
('Huile 1L', 3, 1500, 2000, 5, 25);

INSERT INTO clients (first_name, last_name, phone, email, address) VALUES
('Jean', 'Dupont', '+22501020304', 'jean.dupont@email.com', 'Abidjan, Côte d\'Ivoire'),
('Marie', 'Koné', '+22505060708', 'marie.kone@email.com', 'Yamoussoukro'),
('Ahmed', 'Traoré', '+22507080910', 'ahmed.traore@email.com', 'Bouaké');