import sqlite3

with sqlite3.connect("../db/magazines.db") as conn:
    
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()
    
    def add_publisher(cursor, name):
        try:
            cursor.execute("INSERT INTO publishers (name) VALUES (?)", (name))
        except sqlite3.IntegrityError:
            print(f"{name} is already in the database.")
            
    def add_magazine(cursor, name, publisher_name):
            try:
                cursor.execute("INSERT INTO magazines (name, publisher_name) VALUES (?,?)", (name, publisher_name))
                cursor.execute("SELECT publisher_id FROM publisher WHERE name = ?", (publisher_name,)) 
                results = cursor.fetchall()
                if len(results) > 0:
                    publisher_id = results[0][0]
                else:
                    print(f"There was no publisher named {publisher_name}.")
                    return
                cursor.execute("INSERT INTO magazines (publisher_id) VALUES (?)", (publisher_id))
            except sqlite3.IntegrityError:
                print(f"{name} is already in the database.")
                
    def add_subscriber(cursor, name, magazine_name, address):
            try:
                cursor.execute("SELECT name, magazine_name, address FROM subscribers WHERE name = ? AND magazine_name = ? AND address = ?", (name, magazine_name, address))
                results = cursor.fetchall()
                if len(results) == 0: 
                    cursor.execute("INSERT INTO subscribers (name, magazine_name, address) VALUES (?,?,?)", (name, magazine_name, address))
                    cursor.execute("SELECT magazine_id FROM magazines WHERE name = ?", (magazine_name,)) 
                    results = cursor.fetchall()
                    if len(results) > 0:
                        magazine_id = results[0][0]
                    else:
                        print(f"There was no magazine named {magazine_name}.")
                        return
                    cursor.execute("INSERT INTO subscribers (magazine_id) VALUES (?)", (magazine_id))
                else:
                    print("Duplicate record found.")
                    return
            except sqlite3.IntegrityError:
                    print(f"{name} is already in the database.")

    def add_subscription(cursor, subscriber_name, magazine_name, expiration_date):
                    try:
                        cursor.execute("INSERT INTO subscriptions (subscriber_name, magazine_name, expiration_date) VALUES (?,?,?)", (subscriber_name, magazine_name, expiration_date))
                        cursor.execute("SELECT subscriber_id FROM publisher WHERE name = ?", (subscriber_name,)) 
                        results = cursor.fetchall()
                        if len(results) > 0:
                            subscriber_id = results[0][0]
                        else:
                            print(f"There was no subscriber named {subscriber_name}.")
                            return
                        cursor.execute("SELECT magazine_id FROM magazines WHERE name = ?", (magazine_name,)) 
                        results = cursor.fetchall()
                        if len(results) > 0:
                            magazine_id = results[0][0]
                        else:
                            print(f"There was no magazine named {magazine_name}.")
                            return
                        cursor.execute("INSERT INTO subsriptions (subscriber_id, magazine_id) VALUES (?,?)", (subscriber_id, magazine_id))
                    except sqlite3.IntegrityError:
                        print(f"{subscriber_name} is already in the database.")
    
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
        
        add_publisher(cursor, 'Roadside')
        add_publisher(cursor, 'Carven Publishers')
        add_publisher(cursor, 'Panda House')
        
        add_magazine(cursor, 'Sunday Weekly', 'Roadside')
        add_magazine(cursor, 'Natural Artist', 'Carven Publishers')
        add_magazine(cursor, 'Mellow Vibes', 'Panda House')
        add_magazine(cursor, 'Mountainside Views', 'Roadside')
        
        add_subscriber(cursor, 'Billy Porch', 'Roadside', '123 Avenue, Chicago, IL')
        add_subscriber(cursor, 'Jezebel Sade', 'Mountainside Views', '123 Avenue, Raleigh, NC')
        add_subscriber(cursor, 'Candice Wilson', 'Mellow Vibes', '123 Avenue, Winston-Salem, NC')
        add_subscriber(cursor, 'Courage Cooper', 'Roadside', '123 Avenue, Topeka, KS')
        add_subscriber(cursor, 'Gordon Avery', 'Natural Artist', '123 Avenue, Los Angeles, CA')
        add_subscriber(cursor, 'Zachary Taylor', 'Natural Artist', '123 Avenue, San Francisco, CA')
        add_subscriber(cursor, 'Connor Creech', 'Sunday Weekly', '123 Avenue, San Diego, CA')
        add_subscriber(cursor, 'Sarah Connor', 'Mellow Vibes', '123 Avenue, Whittier, CA')
        
        add_subscription(cursor, 'Billy Porch', 'Roadside', '2026-10-29')
        add_subscription(cursor, 'Jezebel Sade', 'Mountainside Views', '2027-10-29')
        add_subscription(cursor, 'Candice Wilson', 'Mellow Vibes', '2027-01-01')
        add_subscription(cursor, 'Courage Cooper', 'Roadside', '2027-01-01')
        add_subscription(cursor, 'Gordon Avery', 'Natural Artist', '2027-08-01')
        add_subscription(cursor, 'Zachary Taylor', 'Natural Artist', '2027-07-19')
        add_subscription(cursor, 'Connor Creech', 'Sunday Weekly', '2027-02-01')
        add_subscription(cursor, 'Sarah Connor', 'Mellow Vibes', '2027-09-03')
        
        cursor.execute("SELECT * FROM subscribers")
        result = cursor.fetchall()
        for row in result:
            print(row)
            
        cursor.execute("SELECT name FROM magazines ORDER BY name DESC")
        result = cursor.fetchall()
        for row in result:
            print(row)
        
        cursor.execute("SELECT name FROM magazines ORDER BY name DESC")
        result = cursor.fetchall()
        for row in result:
            print(row)
        
        cursor.execute("SELECT m.publisher_id, m.name, p.publisher_id FROM magazines m INNER JOIN publishers p ON p.publisher_id=m.publisher_id WHERE m.name = 'Roadside'")
        result = cursor.fetchall()
        for row in result:
            print(row)
        
    except sqlite3.IntegrityError:
        print(f"Something went wrong.")

conn.commit()
conn.close()