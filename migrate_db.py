"""
Migration script to add missing columns to existing database
"""
import sqlite3
import os

db_path = "instance/hospital_ms.db"

if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Check if role column exists in users table
    cursor.execute("PRAGMA table_info(users)")
    columns = [column[1] for column in cursor.fetchall()]
    
    if 'role' not in columns:
        print("Adding 'role' column to users table...")
        try:
            cursor.execute("ALTER TABLE users ADD COLUMN role VARCHAR(50) DEFAULT 'receptionist'")
            conn.commit()
            print("✅ Column added successfully")
        except Exception as e:
            print(f"⚠️  Error: {e}")
    else:
        print("✅ 'role' column already exists")
    
    # Check if staff_id column exists in bookings table
    cursor.execute("PRAGMA table_info(bookings)")
    columns = [column[1] for column in cursor.fetchall()]
    
    if 'staff_id' not in columns:
        print("Adding 'staff_id' column to bookings table...")
        try:
            cursor.execute("ALTER TABLE bookings ADD COLUMN staff_id INTEGER")
            conn.commit()
            print("✅ Column added successfully")
        except Exception as e:
            print(f"⚠️  Error: {e}")
    else:
        print("✅ 'staff_id' column already exists in bookings")
    
    # Check for notes and created_at columns in bookings
    if 'notes' not in columns:
        cursor.execute("ALTER TABLE bookings ADD COLUMN notes VARCHAR(500)")
        conn.commit()
        print("✅ 'notes' column added")
    
    if 'created_at' not in columns:
        cursor.execute("ALTER TABLE bookings ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
        conn.commit()
        print("✅ 'created_at' column added")
    
    conn.close()
    print("\n✅ Database migration completed!")
else:
    print("Database file not found. Skipping migration.")
