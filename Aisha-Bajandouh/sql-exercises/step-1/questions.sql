-- 1.1 Select the names of all the products in the store.
SELECT name FROM products;
-- 1.2 Select the names and the prices of all the products in the store.
SELECT name, price FROM products;

-- 1.3 Select the name of the products with a price less than or equal to $200.
SELECT name FROM products WHERE price <= 200 ;
-- 1.4 Select all the products with a price between $60 and $120.
SELECT * FROM products WHERE price <= 120 AND price >=60;

-- 1.5 Select the name and price in cents (i.e., the price must be multiplied by 100).
SELECT name, (price)*100 AS cents FROM products; 
-- 1.6 Compute the average price of all the products. ref (https://www.w3resource.com/sql-exercises/sql-retrieve-exercise-26.php)
SELECT AVG(price) From  products;

-- 1.7 Compute the average price of all products with manufacturer code equal to 2.
SELECT AVG(price) FROM  products
WHERE manufacturer = 2;
-- 1.8 Compute the number of products with a price larger than or equal to $180.
SELECT count(code) FROM  products 
WHERE price >= 180;
-- 1.9 Select the name and price of all products with a price larger than or equal to $180, and sort first by price (in descending order), and then by name (in ascending order).
SELECT name, price FROM products 
WHERE price >= 180 
ORDER BY price DESC, name ASC;
-- 1.10 Select all the data from the products, including all the data for each product's manufacturer.
SELECT * FROM products
JOIN manufacturers 
ON manufacturers.code = products.manufacturer;

-- 1.11 Select the product name, price, and manufacturer name of all the products. ref(https://stackoverflow.com/questions/9460435/mysql-selecting-from-two-tables)
SELECT products.name, products.price, manufacturers.name 
FROM products, manufacturers;

-- 1.12 Select the average price of each manufacturer's products, showing only the manufacturer's code.
SELECT AVG(price), manufacturer FROM products 
GROUP BY  manufacturer;
-- 1.13 Select the average price of each manufacturer's products, showing the manufacturer's name.
SELECT AVG(products.price), manufacturers.name
FROM products
join manufacturers on manufacturers.code = products.manufacturer
GROUP BY  manufacturers.name;
-- 1.14 Select the names of manufacturer whose products have an average price larger than or equal to $150.
-- REF (https://stackoverflow.com/questions/42470849/why-are-aggregate-functions-not-allowed-in-where-clause)
SELECT AVG(products.price), manufacturers.name
FROM products
join manufacturers on manufacturers.code = products.manufacturer
GROUP BY  manufacturers.name
HAVING AVG(products.price) >= 150;

-- 1.15 Select the name and price of the cheapest product.
SELECT name, MIN(price) FROM products
GROUP BY name
LIMIT 1;
-- 1.16 Select the name of each manufacturer along with the name and price of its most expensive product.

SELECT manufacturers.name, products.price, products.name
FROM products, manufacturers 
WHERE products.manufacturer = manufacturers.code 
AND products.price =( SELECT MAX( products.Price) FROM  products 
WHERE  products.manufacturer = manufacturers.code);

-- 1.17 Add a new product: Loudspeakers, $70, manufacturer 2.
INSERT INTO products (code ,name, price ,manufacturer)
VALUES (11,'Loudspeakers',70,2);

-- 1.18 Update the name of product 8 to "Laser Printer".
UPDATE products
SET name ='Laser Printer'
WHERE code = 8 ;

-- 1.19 Apply a 10% discount to all products.

SELECT * , price - (price * 0.1) AS discount  FROM products;

-- 1.20 Apply a 10% discount to all products with a price larger than or equal to $120.
SELECT * , price - (price * 0.1) AS discount FROM products WHERE price >= 120;
