import os
from contextlib import contextmanager
import sqlite3

# SQLite database file
DB_PATH = os.getenv('DB_PATH', 'tasks.db')

@contextmanager
def get_db_connection():
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        yield conn
    except Exception as e:
        print(f"✗ Database connection error: {e}")
        raise
    finally:
        if conn:
            conn.close()

def init_db():
    try:
        with get_db_connection() as conn:
            cur = conn.cursor()
            cur.execute('''
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    status TEXT DEFAULT 'pending',
                    priority TEXT DEFAULT 'medium',
                    category TEXT DEFAULT 'work',
                    important INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()
            cur.close()
            print("✓ SQLite table 'tasks' created or already exists")
    except Exception as e:
        print(f"⚠ Error creating table: {e}")

class Task:
    @staticmethod
    def get_all():
        try:
            with get_db_connection() as conn:
                cur = conn.cursor()
                cur.execute('SELECT * FROM tasks ORDER BY created_at DESC')
                rows = cur.fetchall()
                tasks = []
                for row in rows:
                    task = dict(row)
                    task['important'] = bool(task['important'])
                    tasks.append(task)
                cur.close()
                return tasks
        except Exception as e:
            print(f"Error in Task.get_all(): {e}")
            import traceback
            print(traceback.format_exc())
            raise
    
    @staticmethod
    def get_by_id(task_id):
        try:
            with get_db_connection() as conn:
                cur = conn.cursor()
                cur.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
                row = cur.fetchone()
                cur.close()
                if row:
                    task = dict(row)
                    task['important'] = bool(task['important'])
                    return task
                return None
        except Exception as e:
            print(f"Error in Task.get_by_id(): {e}")
            raise
    
    @staticmethod
    def create(title, description='', status='pending', priority='medium', category='work', important=False):
        try:
            with get_db_connection() as conn:
                cur = conn.cursor()
                cur.execute(
                    'INSERT INTO tasks (title, description, status, priority, category, important) VALUES (?, ?, ?, ?, ?, ?)',
                    (title, description, status, priority, category, 1 if important else 0)
                )
                task_id = cur.lastrowid
                conn.commit()
                cur.close()
                return Task.get_by_id(task_id)
        except Exception as e:
            print(f"Error in Task.create(): {e}")
            import traceback
            print(traceback.format_exc())
            raise
    
    @staticmethod
    def update(task_id, data):
        updates = []
        values = []
        
        if 'title' in data:
            updates.append('title = ?')
            values.append(data['title'])
        if 'description' in data:
            updates.append('description = ?')
            values.append(data['description'])
        if 'status' in data:
            updates.append('status = ?')
            values.append(data['status'])
        if 'priority' in data:
            updates.append('priority = ?')
            values.append(data['priority'])
        if 'category' in data:
            updates.append('category = ?')
            values.append(data['category'])
        if 'important' in data:
            updates.append('important = ?')
            values.append(1 if data['important'] else 0)
        
        if not updates:
            return Task.get_by_id(task_id)
        
        updates.append('updated_at = CURRENT_TIMESTAMP')
        values.append(task_id)
        
        try:
            with get_db_connection() as conn:
                cur = conn.cursor()
                query = f'UPDATE tasks SET {", ".join(updates)} WHERE id = ?'
                cur.execute(query, values)
                conn.commit()
                rowcount = cur.rowcount
                cur.close()
                if rowcount > 0:
                    return Task.get_by_id(task_id)
                return None
        except Exception as e:
            print(f"Error in Task.update(): {e}")
            raise
    
    @staticmethod
    def delete(task_id):
        try:
            with get_db_connection() as conn:
                cur = conn.cursor()
                cur.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
                conn.commit()
                rowcount = cur.rowcount
                cur.close()
                return rowcount > 0
        except Exception as e:
            print(f"Error in Task.delete(): {e}")
            raise
