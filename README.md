# TaskManager

Task management application with frontend and backend services.

## Project Structure

```
/
├── frontend/          # Frontend application (Vite)
│   ├── src/          # Source code
│   ├── public/       # Public assets
│   ├── package.json
│   ├── vite.config.js
│   └── Dockerfile
│
├── backend/          # Backend API (Flask)
│   ├── main.py       # Main application file
│   ├── models.py     # Database models
│   ├── tasks.db      # SQLite database (created automatically)
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml
└── README.md
```

## Getting Started

### Запуск через Docker

```bash
docker-compose up --build
```

После запуска:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

База данных SQLite создастся автоматически в файле `backend/tasks.db`.

## API Endpoints

- `GET /api/tasks` - Get all tasks
- `GET /api/tasks/<id>` - Get task by ID
- `POST /api/tasks` - Create a new task
- `PUT /api/tasks/<id>` - Update a task
- `DELETE /api/tasks/<id>` - Delete a task

## Features

### Frontend (Vue 3)
- Главная страница с приветствием
- Список задач с фильтрацией и сортировкой
- Создание новых задач
- Редактирование задач
- Удаление задач
- Изменение статуса задач
- Компонентная архитектура
- Использование слотов
- Vue Router для навигации
- Валидация форм
- Responsive дизайн

### Backend (Flask)
- REST API
- SQLite база данных
- CRUD операции
- CORS поддержка

