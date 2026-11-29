import pandas as pd
import sqlite3

with sqlite3.connect("../db/lesson.db") as conn:
    sql_statement = """SELECT line_items.line_item_id, line_items.quantity, line_items.product_id, line_items.product_name, line_items.price, products.* FROM line_items JOIN products ON line_items.product_id = products.product_id"""
    df = pd.read_sql_query(sql_statement, conn)
    df.head(5)