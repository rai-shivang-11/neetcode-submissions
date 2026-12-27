-- Write your query below
SELECT name FROM sales_person WHERE sales_id not in (SELECT DISTINCT sales_id FROM orders WHERE com_id in (SELECT com_id FROM company WHERE name = 'CRIMSON'))