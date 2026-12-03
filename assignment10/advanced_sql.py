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
        ORDER BY total_price DESC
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
             INNER JOIN a
                ON c.customer_id = a.customer_id
            GROUP BY c.customer_id
            ORDER BY average_total_price DESC
            """
    cursor.execute(query)
    results = cursor.fetchall()
    total_df = pd.DataFrame(results, columns = ['customer_name', 'average_total_price'])
    print(total_df.to_string(index=False)) 
    
    # Task 3
    
    query = """
                SELECT 
                    e.employee_id,
                    c.customer_id,
                    p.product_id
                 FROM orders AS o
                 INNER JOIN line_items AS i 
                     ON o.order_id = i.order_id
                 INNER JOIN products AS p 
                     ON i.product_id = p.product_id
                 GROUP BY o.order_id, o.customer_id)
                 
                 \\
                """
        
            
except sqlite3.OperationalError as e:
    print(f"{e.sqlite_errorname} - {e}")

conn.close()