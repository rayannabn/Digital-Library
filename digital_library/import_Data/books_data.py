import sqlite3
import csv

# Connect to Django's default database
conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

# Import CSV data into the Digital Library Books table
with open('books_data.csv', 'r') as file:
    csv_reader = csv.DictReader(file)
    
    for row in csv_reader:
        cursor.execute('''
            INSERT OR REPLACE INTO "Digital Library Books" 
            (book_id, book_name, author, author_email, price, published_date, available_stocks)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            int(row['book_id']),
            row['book_name'],
            row['author'],
            row['author_email'],
            float(row['price']),
            row['published_date'],
            int(row['available_stocks'])
        ))

# Commit changes
conn.commit()

# Verify
cursor.execute('SELECT COUNT(*) FROM "Digital Library Books"')
count = cursor.fetchone()[0]
print(f"✓ Successfully imported {count} book records into db.sqlite3!")

# Show first 5 books
print("\nFirst 5 books:")
cursor.execute('SELECT book_id, book_name, author, price, available_stocks FROM "Digital Library Books" LIMIT 5')
for row in cursor.fetchall():
    print(f"ID: {row[0]}, Title: {row[1]}, Author: {row[2]}, Price: ₹{row[3]}, Stock: {row[4]}")

conn.close()