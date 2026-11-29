import sqlite3

with sqlite3.connect("../db/magazines.db") as conn:
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()
    
    try: 
        
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
        publisher_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
        )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS magazines (
            magazine_id INTEGER PRIMARY KEY,
            FOREIGN KEY (magazine_id) REFERENCES publishers (publisher_id),
            name TEXT NOT NULL UNIQUE
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            FOREIGN KEY (subscriber_id) REFERENCES magazines (magazine_id),
            name TEXT NOT NULL UNIQUE
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            FOREIGN KEY (subscription_id) REFERENCES subscribers (subscriber_id),
            FOREIGN KEY (subscription_id) REFERENCES magazines (magazine_id),
            name TEXT NOT NULL UNIQUE
            )
        """)
        
    except sqlite3.IntegrityError:
        print("Jasmine is already in the database.")
        
    #conn.close()
