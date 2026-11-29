import sqlite3

with sqlite3.connect("../db/magazines.db") as conn:
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
        publisher_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
        )
        """)
    
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS magazines (
            magazine_id INTEGER PRIMARY KEY,
            FOREIGN KEY (publisher_id) REFERENCES publishers (publisher_id),
            name TEXT NOT NULL UNIQUE
            )
        """)
    
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id),
            ADDRESS VARCHART NOT NULL
            name TEXT NOT NULL
            )
        """)
    
    cursor.execute("""
            CREATE TABLE IF NOT EXISTS subscriptions (
            subscription_id INTEGER PRIMARY KEY,
            FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id),
            FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id),
            name TEXT NOT NULL
            exipiration_date DATE NOT NULL
            
            )
        """)
 
    try:
        cursor.execute("INSERT INTO publishers (name) VALUES ('Roadside')")
    except sqlite3.IntegrityError:
        print(f"Roadside is already in the database.")
        try:
            cursor.execute("INSERT INTO subscribers (name) VALUES ('Roadside')")
        except sqlite3.IntegrityError:
            print(f"Roadside is already in the database.")
conn.commit()
conn.close()