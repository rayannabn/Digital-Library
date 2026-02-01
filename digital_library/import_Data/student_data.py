import sqlite3
import csv

# Connect to SQLite database (creates if doesn't exist)
conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()


#

# Read CSV and insert data
with open(r'/home/rayan/Desktop/projects/digital_library/students_data.csv', 'r') as file:
    csv_reader = csv.DictReader(file)
    
    for row in csv_reader:
        cursor.execute('''
            INSERT OR REPLACE INTO Student 
            (student_id, student_fanme, student_lname, student_email, student_fees, student_join_date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            int(row['student_id']),
            row['student_fanme'],
            row['student_lname'],
            row['student_email'],
            float(row['student_fees']),
            row['student_join_date']
        ))

# Commit changes
conn.commit()

# Verify data was inserted
cursor.execute('SELECT COUNT(*) FROM Student')
count = cursor.fetchone()[0]
print(f"✓ Successfully imported {count} student records!")

# Show first 5 records
print("\nFirst 5 students:")
cursor.execute('SELECT * FROM Student LIMIT 5')
for row in cursor.fetchall():
    print(row)

# Close connection
conn.close()
print("\n✓ Database saved as 'students.db'")