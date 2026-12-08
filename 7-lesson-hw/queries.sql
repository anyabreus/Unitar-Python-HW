-- Домашнє завдання 7: запити до бази моєї програми
-- Програма: renovation calculator
-- База: my_app.db

-- ===== C1. Три SELECT з WHERE, ORDER BY або LIMIT =====

-- 1) Питання:
--    Які записи з таблиці renovation_items мають ціну за одиницю менше 300?

SELECT name, price FROM renovation_items
WHERE price < 300;

--    Результат:
--      name               price
-- Штукатурка стін	        280
-- Шпаклювання стін	        190
-- Монтаж електрофурнітури	120
-- Утеплювач	            200
-- Ґрунтовка	            145


-- 2) Питання:
--    Які записи з таблиці renovation_items мають найменшу ціну за одиницю?

SELECT name, price FROM renovation_items
ORDER BY price ASC;

--    Результат:
--      name                   price
-- Монтаж електрофурнітури	    120
-- Ґрунтовка	                145
-- Шпаклювання стін	            190
-- Утеплювач	                200
-- Штукатурка стін	            280
-- Клей для плитки	            320
-- Укладання плитки	            750
-- Ламінат	                    780
-- Керамограніт	                890
-- Монтаж міжкімнатних дверей	1800


-- 3) Питання:
--    Які 3 записи з таблиці renovation_items мають найбільшу ціну за одиницю?

SELECT name, price FROM renovation_items
ORDER BY price DESC
LIMIT 3;

--    Результат:
--      name                   price
-- Монтаж міжкімнатних дверей	1800
-- Керамограніт	                890
-- Ламінат	                    780


-- ===== C2. Два JOIN =====

-- 4) INNER JOIN. Питання:
--    Які записи з таблиці renovation_items мають категорію "Матеріали"?

SELECT ri.name, ri.price, c.name AS category
FROM renovation_items AS ri
JOIN categories AS c ON ri.category_id = c.id
WHERE c.name = 'Матеріали';

--    Результат:
--      name          price   category
-- Утеплювач	       200	  Матеріали
-- Керамограніт	       890	  Матеріали
-- Ламінат	           780	  Матеріали
-- Клей для плитки	   320	  Матеріали
-- Ґрунтовка	       145	  Матеріали


-- 5) LEFT JOIN (якщо можна — пошук «без пари»: WHERE ... IS NULL). Питання:
--    Чи є одиниці вимірювання в таблиці units, які не використовуються в таблиці renovation_items?

SELECT u.name
FROM units AS u
LEFT JOIN renovation_items AS ri ON ri.unit_id = u.id
WHERE ri.unit_id IS NULL;

--    Результат:
-- name
-- кг
-- м


-- ===== C3. Агрегати і GROUP BY =====

-- 6) GROUP BY. Питання:
--    Яка загальна вартість для кожної категорії в таблиці renovation_items?

SELECT c.name AS category, SUM(ri.price * ri.quantity) AS total_price
FROM renovation_items AS ri
JOIN categories AS c ON ri.category_id = c.id
GROUP BY category;

--    Результат:
-- category		total_price
-- Матеріали	   82440
-- Роботи	       131100


-- 7) GROUP BY + HAVING. Питання:
--    Які категорії в таблиці renovation_items мають загальну вартість більше 100000?

SELECT c.name AS category, SUM(ri.price * ri.quantity) AS total_price
FROM renovation_items AS ri
JOIN categories AS c ON ri.category_id = c.id
GROUP BY category
HAVING total_price > 100000;

--    Результат:
-- category		total_price
-- Роботи	      131100
