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
                    publisher_id INTEGER,
                    publisher_name VARCHAR NOT NULL,
                    FOREIGN KEY (publisher_id) REFERENCES publishers (publisher_id),
                    name TEXT NOT NULL UNIQUE
                    )
                """)
        
        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS subscribers (
                    subscriber_id INTEGER PRIMARY KEY,
                    magazine_id INTEGER,
                    name TEXT NOT NULL,
                    magazine_name VARCHAR NOT NULL,
                    FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id),
                    address VARCHART NOT NULL
                    )
                """)
        
        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS subscriptions (
                    subscription_id INTEGER PRIMARY KEY,
                    subscriber_id INTEGER,
                    subscriber_name VARCHAR NOT NULL,
                    magazine_id INTEGER,
                    magazine_name VARCHAR NOT NULL,
                    FOREIGN KEY (subscriber_id) REFERENCES subscribers (subscriber_id),
                    FOREIGN KEY (magazine_id) REFERENCES magazines (magazine_id),
                    name TEXT NOT NULL,
                    exipiration_date DATE NOT NULL
                    
                    )
                """)
        
        cursor.execute("INSERT INTO publishers (name) VALUES ('Roadside', 'Carven Publishers', 'Panda House')")
        
        cursor.execute("INSERT INTO magazines (name, pulisher_name) VALUES ('Sunday Weekly', 'Roadside')")
        cursor.execute("INSERT INTO magazines (name, pulisher_name) VALUES ('Nature's Artist', 'Carven Publishers')")
        cursor.execute("INSERT INTO magazines (name, pulisher_name) VALUES ('Mellow Vibes', 'Panda House')")
        cursor.execute("INSERT INTO magazines (name, pulisher_name) VALUES ('Mountainside Views', 'Roadside')")
        
        cursor.execute("INSERT INTO subscribers (name, magazine_name, address) VALUES ('Billy Porch', 'Roadside', '123 Avenue, Chicago, IL')")
        cursor.execute("INSERT INTO subscribers (name, magazine_name, address) VALUES ('Jezebel Sade', 'Mountainside Views', '123 Avenue, Raleigh, NC')")
        cursor.execute("INSERT INTO subscribers (name, magazine_name, address) VALUES ('Candice Wilson', 'Mellow Vibes', '123 Avenue, Winston-Salem, NC')")
        cursor.execute("INSERT INTO subscribers (name, magazine_name, address) VALUES ('Courage Cooper', 'Roadside', '123 Avenue, Topeka, KS')")
        cursor.execute("INSERT INTO subscribers (name, magazine_name, address) VALUES ('Gordon Avery', 'Nature's Artist', '123 Avenue, Los Angeles, CA')")
        cursor.execute("INSERT INTO subscribers (name, magazine_name, address) VALUES ('Zachary Taylor', 'Nature's Artist', '123 Avenue, San Francisco, CA')")
        cursor.execute("INSERT INTO subscribers (name, magazine_name, address) VALUES ('Connor Creech', 'Sunday Weekly', '123 Avenue, San Diego, CA')")
        cursor.execute("INSERT INTO subscribers (name, magazine_name, address) VALUES ('Sarah Connor', 'Mellow Vibes', '123 Avenue, Whittier, CA')")
        
        cursor.execute("INSERT INTO subscriptions (subscriber_name, magazine_name, expiration_date) VALUES ('Billy Porch', 'Roadside', '2026-10-29')")
        cursor.execute("INSERT INTO subscriptions (subscriber_name, magazine_name, expiration_date) VALUES ('Jezebel Sade', 'Mountainside Views', '2027-10-29')")
        cursor.execute("INSERT INTO subscriptions (subscriber_name, magazine_name, expiration_date) VALUES ('Candice Wilson', 'Mellow Vibes', '2027-01-01')")
        cursor.execute("INSERT INTO subscriptions (subscriber_name, magazine_name, expiration_date) VALUES ('Courage Cooper', 'Roadside', '2027-01-01')")
        cursor.execute("INSERT INTO subscriptions (subscriber_name, magazine_name, expiration_date) VALUES ('Gordon Avery', 'Nature's Artist', '2027-08-01')")
        cursor.execute("INSERT INTO subscriptions (subscriber_name, magazine_name, expiration_date) VALUES ('Zachary Taylor', 'Nature's Artist', '2027-07-19')")
        cursor.execute("INSERT INTO subscriptions (subscriber_name, magazine_name, expiration_date) VALUES ('Connor Creech', 'Sunday Weekly', '2027-02-01')")
        cursor.execute("INSERT INTO subscriptions (subscriber_name, magazine_name, expiration_date) VALUES ('Sarah Connor', 'Mellow Vibes', '2027-09-03')")
        
        
        
        
    except sqlite3.IntegrityError:
        print(f"Something went wrong.")

conn.commit()
conn.close()