import sqlite3
from pathlib import Path
import random
from datetime import datetime, timedelta

def create_database():
    """Create sample database with employees and departments."""
    
    # Ensure data directory exists
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    db_path = data_dir / "sample.db"
    
    # Remove existing database
    if db_path.exists():
        db_path.unlink()
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create departments table
    cursor.execute("""
        CREATE TABLE departments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)
    
    # Create employees table
    cursor.execute("""
        CREATE TABLE employees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            salary REAL NOT NULL,
            hire_date TEXT NOT NULL,
            department_id INTEGER NOT NULL,
            FOREIGN KEY (department_id) REFERENCES departments(id)
        )
    """)
    
    # Insert departments
    departments = [
        (1, 'Engineering'),
        (2, 'Marketing'), 
        (3, 'Sales'),
        (4, 'HR'),
        (5, 'Finance')
    ]
    
    cursor.executemany("INSERT INTO departments (id, name) VALUES (?, ?)", departments)
    
    # Insert employees
    first_names = ['John', 'Jane', 'Mike', 'Sarah', 'David', 'Lisa', 'Tom', 'Emma', 'Chris', 'Anna']
    last_names = ['Smith', 'Johnson', 'Brown', 'Davis', 'Wilson', 'Miller', 'Moore', 'Taylor', 'Anderson', 'Thomas']
    
    employees = []
    for i in range(1, 21):
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        email = f"{first_name.lower()}.{last_name.lower()}{i}@company.com"
        salary = random.randint(50000, 120000)
        hire_date = (datetime.now() - timedelta(days=random.randint(30, 1825))).strftime('%Y-%m-%d')
        department_id = random.randint(1, 5)
        
        employees.append((first_name, last_name, email, salary, hire_date, department_id))
    
    cursor.executemany("""
        INSERT INTO employees (first_name, last_name, email, salary, hire_date, department_id) 
        VALUES (?, ?, ?, ?, ?, ?)
    """, employees)
    
    conn.commit()
    conn.close()
    
    print(f"✅ Database created: {db_path}")
    print(f"✅ Added {len(departments)} departments")
    print(f"✅ Added {len(employees)} employees")

if __name__ == "__main__":
    create_database()
