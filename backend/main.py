from flask import Flask, jsonify, request
from flask_cors import CORS
from models import init_db, Task
import time

app = Flask(__name__)
CORS(app)

# Initialize database with retry logic
def init_db_with_retry(max_retries=5, delay=2):
    for attempt in range(max_retries):
        try:
            init_db()
            print("Database initialized successfully")
            return
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"Database connection failed, retrying in {delay} seconds... ({attempt + 1}/{max_retries})")
                print(f"Error: {e}")
                time.sleep(delay)
            else:
                print(f"Failed to initialize database after {max_retries} attempts: {e}")
                print("WARNING: Application will start but database operations may fail!")
                # Не останавливаем приложение, чтобы можно было увидеть ошибки

# Initialize database (не останавливаем приложение при ошибке)
try:
    init_db_with_retry()
except Exception as e:
    print(f"WARNING: Could not initialize database: {e}")
    print("Application will start, but database operations may fail.")
    print("Please create the 'tasks' table manually in Adminer if it doesn't exist.")
    print("You can continue using the app - the table might already exist.")

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    try:
        tasks = Task.get_all()
        return jsonify(tasks)
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error getting tasks: {e}")
        print(f"Full traceback:\n{error_details}")
        return jsonify({'error': f'Database error: {str(e)}', 'details': str(e)}), 500

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    task = Task.get_by_id(task_id)
    if task:
        return jsonify(task)
    return jsonify({'error': 'Task not found'}), 404

@app.route('/api/tasks', methods=['POST'])
def create_task():
    try:
        data = request.json
        task = Task.create(
            data.get('title'),
            data.get('description', ''),
            data.get('status', 'pending'),
            data.get('priority', 'medium'),
            data.get('category', 'work'),
            data.get('important', False)
        )
        return jsonify(task), 201
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error creating task: {e}")
        print(f"Full traceback:\n{error_details}")
        return jsonify({'error': f'Database error: {str(e)}', 'details': str(e)}), 500

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    try:
        data = request.json
        task = Task.update(task_id, data)
        if task:
            return jsonify(task)
        return jsonify({'error': 'Task not found'}), 404
    except Exception as e:
        print(f"Error updating task: {e}")
        return jsonify({'error': f'Database connection failed: {str(e)}'}), 502

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    try:
        if Task.delete(task_id):
            return jsonify({'message': 'Task deleted'}), 200
        return jsonify({'error': 'Task not found'}), 404
    except Exception as e:
        print(f"Error deleting task: {e}")
        return jsonify({'error': f'Database connection failed: {str(e)}'}), 502

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
