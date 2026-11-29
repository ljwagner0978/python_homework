import pandas as pd
import sqlite3

with sqlite3.connect("../db/lesson.db") as conn:
    sql_statement = """SELECT line_items.line_item_id, line_items.quantity, line_items.product_id, products.product_name, products.price, FROM line_items JOIN products ON line_items.product_id = products.product_id"""
    df = pd.read_sql_query(sql_statement, conn)
    first_5 = df.head(5)
    print(first_5)
    
    df['total'] = df['quantity'] * df['price']
    
    aggdf = df.groupby(['product_id']).agg({'line_item_id': 'count', 'total': 'sum', 'product_name': 'first'}).reset_index()
    check = aggdf.head(5)
    print(check)
    
    sorted_aggdf = aggdf.sort_values(by='product_name',ascending=False,inplace=True)
    sorted_aggdf.to_csv('order_summary.csv', sep = ',')