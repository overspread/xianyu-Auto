import sqlite3
import os

# Check if database exists
db_path = "xianyu_monitor.db"
if not os.path.exists(db_path):
    print("Database file does not exist")
else:
    print("Database file exists")
    
    # Connect to database
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Check task_logs table schema
    try:
        cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND tbl_name='task_logs'")
        result = cursor.fetchone()
        if result:
            print("task_logs table schema:")
            print(result[0])
        else:
            print("task_logs table not found")
    except Exception as e:
        print(f"Error checking task_logs table: {e}")
    
    # Check if timestamp column exists
    try:
        cursor.execute("PRAGMA table_info(task_logs)")
        columns = cursor.fetchall()
        print("\nColumns in task_logs table:")
        for col in columns:
            print(f"- {col[1]} ({col[2]})")
            
        # Check if timestamp column exists
        timestamp_exists = any(col[1] == 'timestamp' for col in columns)
        print(f"\nTimestamp column exists: {timestamp_exists}")
        
    except Exception as e:
        print(f"Error checking table columns: {e}")
    
    conn.close()