import pandas as pd
import sqlite3

try:
    # Task 1
    
    conn = sqlite3.connect("../db/lesson.db")
    cursor = conn.cursor()

    query = """
        SELECT 
            o.order_id,
            SUM(i.quantity * p.price) AS total_price
        FROM orders AS o
        INNER JOIN line_items AS i 
            ON o.order_id = i.order_id
        INNER JOIN products AS p 
            ON i.product_id = p.product_id
        GROUP BY o.order_id
        ORDER BY o.order_id
        LIMIT 5;
        """
        
    cursor.execute(query)
    results = cursor.fetchall()
    total_df = pd.DataFrame(results, columns = ['order_id', 'total_price'])
    print(total_df.to_string(index=False))
    
    # Task 2
    
    query = """
            WITH a as (SELECT 
                 o.order_id,
                 o.customer_id,
                 SUM(i.quantity * p.price) AS total_price
             FROM orders AS o
             INNER JOIN line_items AS i 
                 ON o.order_id = i.order_id
             INNER JOIN products AS p 
                 ON i.product_id = p.product_id
             GROUP BY o.order_id, o.customer_id)
             
             SELECT c.customer_name,
             AVG(a.total_price) as average_total_price
             FROM customers AS c
             LEFT JOIN a
                ON c.customer_id = a.customer_id
            GROUP BY c.customer_id
            ORDER BY average_total_price DESC;
            """
    cursor.execute(query)
    results = cursor.fetchall()
    total_df = pd.DataFrame(results, columns = ['customer_name', 'average_total_price'])
    print(total_df.to_string(index=False)) 
    
except sqlite3.OperationalError as e:
    print(f"{e.sqlite_errorname} - {e}")
    
conn.close()

# Task 3
    
try:
    
    with sqlite3.connect("../db/lesson.db") as conn:
    
        conn.execute("PRAGMA foreign_keys = 1")
        cursor = conn.cursor()
        
        query1 = """
                SELECT employee_id
                FROM employees
                WHERE first_name = ?
                AND last_name = ?;
                """
                
        query2 = """ 
                SELECT customer_id
                FROM customers
                WHERE customer_name = ?;
                """
            
        query3 = """
                SELECT product_id
                FROM products
                ORDER BY price ASC
                LIMIT 5;
                """
        cursor.execute(query1, ('Miranda', 'Harris'))
        employee_id = cursor.fetchall()[0][0]
        cursor.execute(query2, ('Perez and Sons',))
        customer_id = cursor.fetchall()[0][0]
        cursor.execute(query3)
        results = cursor.fetchall()
        product_ids = []
        for row in results:
            product_ids.append(row[0])
        
        if employee_id and customer_id and product_ids:
            date = '12/3/2026'
            cursor.execute("SELECT customer_id, employee_id, date FROM orders WHERE customer_id = ? AND employee_id = ? AND date = ?", (customer_id, employee_id, date))
            results = cursor.fetchall()
            if len(results) == 0:
                cursor.execute("INSERT INTO orders (customer_id, employee_id, date) VALUES (?,?,?) RETURNING order_id", (customer_id, employee_id, date))
                order_id = cursor.fetchall()[0][0]
            else:
                cursor.execute("SELECT order_id from orders WHERE customer_id = ? AND employee_id = ? AND date = ?",(customer_id, employee_id, date))
                order_id = cursor.fetchall()[0][0]
        
        for prod in product_ids:
            cursor.execute("SELECT order_id, product_id, quantity FROM line_items WHERE order_id = ? AND product_id = ? AND quantity = ?", (order_id, prod, 10))
            results = cursor.fetchall()
            if len(results) == 0:
                cursor.execute("INSERT INTO line_items (order_id, product_id, quantity) VALUES (?,?,?) RETURNING line_item_id", (order_id, prod, 10))
                line_item_id = cursor.fetchall()[0][0]
            else:
                cursor.execute("SELECT line_item_id FROM line_items WHERE order_id = ? AND product_id = ? AND quantity = ?",(order_id, prod, 10))
                line_item_id = cursor.fetchall()[0][0]
                
            query5 = """
                    SELECT i.line_item_id,
                    i.quantity,
                    p.product_name
                    FROM line_items AS i
                    INNER JOIN products AS p
                        ON i.product_id = p.product_id
                    WHERE i.line_item_id = ?;
                    """
            cursor.execute(query5, (line_item_id,))
            print(cursor.fetchall())
                          
except sqlite3.OperationalError as e:
    print(f"{e.sqlite_errorname} - {e}")

conn.close()

# Task 4

try:
    
    conn = sqlite3.connect("../db/lesson.db")
    cursor = conn.cursor()
    
    query = """
            SELECT 
                e.first_name,
                e.last_name,
                e.employee_id,
                COUNT(o.order_id)
            FROM employees AS e
            LEFT JOIN orders AS o
                ON e.employee_id = o.employee_id
            GROUP BY e.employee_id
            HAVING COUNT(o.order_id) > 5;
            """
            
    cursor.execute(query)
    results = cursor.fetchall()
    total_df = pd.DataFrame(results, columns = ['first_name', 'last_name', 'employee_id', 'Order Count'])
    print(total_df.to_string(index=False))
    
except sqlite3.OperationalError as e:
    print(f"{e.sqlite_errorname} - {e}")

conn.close()