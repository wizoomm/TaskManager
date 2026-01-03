<template>
  <div class="task-item" :class="{ 'task-completed': task.status === 'completed' }">
    <div class="task-content">
      <div class="task-header">
        <h3 class="task-title">{{ task.title }}</h3>
        <div class="task-badges">
          <span v-if="task.important" class="badge badge-important">Важно</span>
          <span class="badge" :class="`badge-${task.priority}`">{{ getPriorityLabel(task.priority) }}</span>
          <span class="badge badge-category">{{ task.category }}</span>
        </div>
      </div>
      <p v-if="task.description" class="task-description">{{ task.description }}</p>
      <div class="task-meta">
        <span class="task-date">Создано: {{ formatDate(task.created_at) }}</span>
        <span class="task-status" :class="`status-${task.status}`">{{ getStatusLabel(task.status) }}</span>
      </div>
    </div>
    <div class="task-actions">
      <button @click="$emit('edit')" class="btn btn-warning">Редактировать</button>
      <button @click="$emit('delete')" class="btn btn-danger">Удалить</button>
      <button @click="$emit('toggle-status')" class="btn btn-secondary">
        Изменить статус
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'TaskItem',
  props: {
    task: {
      type: Object,
      required: true
    }
  },
  emits: ['toggle-status', 'edit', 'delete'],
  methods: {
    formatDate(dateString) {
      const date = new Date(dateString)
      return date.toLocaleDateString('ru-RU', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    },
    getStatusLabel(status) {
      const labels = {
        'pending': 'В работе',
        'completed': 'Выполнено'
      }
      return labels[status] || status
    },
    getPriorityLabel(priority) {
      const labels = {
        'low': 'Низкий',
        'medium': 'Средний',
        'high': 'Высокий'
      }
      return labels[priority] || priority
    }
  }
}
</script>

<style scoped>
.task-item {
  background: white;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 15px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.15);
  transition: all 0.3s;
  display: flex;
  justify-content: space-between;
  gap: 20px;
}

.task-item:hover {
  box-shadow: 0 4px 8px rgba(0,0,0,0.15);
}

.task-item.task-completed {
  opacity: 0.7;
}

.task-content {
  flex: 1;
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 10px;
  gap: 15px;
}

.task-title {
  font-size: 20px;
  font-weight: 600;
  color: #333;
  margin: 0;
}

.task-badges {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.badge {
  padding: 4px 10px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 500;
  background-color: #e0e0e0;
  color: #666;
}

.badge-important {
  background-color: #fff3cd;
  color: #856404;
}

.badge-low {
  background-color: #d4edda;
  color: #155724;
}

.badge-medium {
  background-color: #fff3cd;
  color: #856404;
}

.badge-high {
  background-color: #f8d7da;
  color: #721c24;
}

.badge-category {
  background-color: #d1ecf1;
  color: #0c5460;
}

.task-description {
  color: #666;
  margin-bottom: 10px;
  line-height: 1.6;
}

.task-meta {
  display: flex;
  gap: 15px;
  font-size: 14px;
  color: #999;
}

.task-status {
  font-weight: 500;
}

.status-pending {
  color: #2c2c2c;
}

.status-completed {
  color: #4CAF50;
}

.task-actions {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.task-actions .btn {
  min-width: 120px;
  padding: 8px 16px;
  font-size: 13px;
}

@media (max-width: 768px) {
  .task-item {
    flex-direction: column;
  }
  
  .task-actions {
    flex-direction: row;
    flex-wrap: wrap;
  }
  
  .task-actions .btn {
    flex: 1;
    min-width: auto;
  }
}
</style>

