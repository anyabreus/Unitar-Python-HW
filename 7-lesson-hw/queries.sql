-- Домашнє завдання 7: запити до бази моєї програми
-- Програма: renovation calculator
-- База: my_app.db

-- ===== C1. Три SELECT з WHERE, ORDER BY або LIMIT =====

-- 1) Питання:
--    Які записи з таблиці renovation_items мають ціну за одиницю менше 300?

--    Результат:
SELECT name, price FROM renovation_items
WHERE price < 300;


-- 2) Питання:
--    Відсортувати записи з таблиці renovation_items за ціною за одиницю у порядку зростання.

--    Результат:
SELECT name, price FROM renovation_items
ORDER BY price ASC;

-- 3) Питання:
--    Які 3 записи з таблиці renovation_items мають найбільшу ціну за одиницю?

--    Результат:
SELECT name, price FROM renovation_items
ORDER BY price DESC
LIMIT 3;


-- ===== C2. Два JOIN =====

-- 4) INNER JOIN. Питання:
--    Які записи з таблиці renovation_items мають категорію "Матеріали"?

--    Результат:
SELECT ri.name, ri.price, c.name AS category
FROM renovation_items AS ri
JOIN categories AS c ON ri.category_id = c.id
WHERE c.name = 'Матеріали';


-- 5) LEFT JOIN (якщо можна — пошук «без пари»: WHERE ... IS NULL). Питання:
--    Чи є одиниці вимірювання в таблиці units, які не використовуються в таблиці renovation_items?

--    Результат:
SELECT u.name
FROM units AS u
LEFT JOIN renovation_items AS ri ON ri.unit_id = u.id
WHERE ri.unit_id IS NULL;

-- ===== C3. Агрегати і GROUP BY =====

-- 6) GROUP BY. Питання:
--    Яка загальна вартість для кожної категорії в таблиці renovation_items?

--    Результат:
SELECT c.name AS category, SUM(ri.price * ri.quantity) AS total_price
FROM renovation_items AS ri
JOIN categories AS c ON ri.category_id = c.id
GROUP BY category;

-- 7) GROUP BY + HAVING. Питання:
--    Які категорії в таблиці renovation_items мають загальну вартість більше 100000?

--    Результат:
SELECT c.name AS category, SUM(ri.price * ri.quantity) AS total_price
FROM renovation_items AS ri
JOIN categories AS c ON ri.category_id = c.id
GROUP BY category
HAVING total_price > 100000;
