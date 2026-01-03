<template>
  <div class="tasks-page">
    <div class="container">
      <div class="page-header">
        <h1>Список задач</h1>
        <router-link :to="{ name: 'task-create' }" class="btn btn-primary">
          Создать задачу
        </router-link>
      </div>

      <div class="filters-section card">
        <h3>Фильтры и сортировка</h3>
        <div class="filters">
          <div class="filter-group">
            <label>Статус:</label>
            <select v-model="statusFilter" class="filter-select">
              <option value="all">Все</option>
              <option value="pending">В работе</option>
              <option value="completed">Выполненные</option>
            </select>
          </div>
          <div class="filter-group">
            <label>Сортировка:</label>
            <select v-model="sortBy" class="filter-select">
              <option value="date">По дате добавления</option>
              <option value="alphabet">По алфавиту</option>
            </select>
          </div>
        </div>
      </div>

      <TaskList
        :tasks="tasks"
        :status-filter="statusFilter"
        :sort-by="sortBy"
        :loading="loading"
        :error="error"
        @toggle-status="handleToggleStatus"
        @edit="handleEdit"
        @delete="handleDelete"
      />
    </div>
  </div>
</template>

<script>
import TaskList from '../components/TaskList.vue'
import api from '../services/api'

export default {
  name: 'TasksList',
  components: {
    TaskList
  },
  data() {
    return {
      tasks: [],
      loading: false,
      error: null,
      statusFilter: 'all',
      sortBy: 'date'
    }
  },
  mounted() {
    this.fetchTasks()
  },
  watch: {
    // Обновляем список при изменении маршрута
    '$route'() {
      this.fetchTasks()
    }
  },
  methods: {
    async fetchTasks() {
      this.loading = true
      this.error = null
      try {
        this.tasks = await api.getTasks()
      } catch (err) {
        this.error = 'Ошибка при загрузке задач: ' + (err.message || 'Неизвестная ошибка')
        console.error(err)
      } finally {
        this.loading = false
      }
    },
    async handleToggleStatus(task) {
      try {
        const newStatus = task.status === 'completed' ? 'pending' : 'completed'
        await api.updateTask(task.id, { status: newStatus })
        await this.fetchTasks()
      } catch (err) {
        alert('Ошибка при изменении статуса задачи')
        console.error(err)
      }
    },
    handleEdit(id) {
      this.$router.push({ name: 'task-edit', params: { id } })
    },
    async handleDelete(id) {
      if (confirm('Вы уверены, что хотите удалить эту задачу?')) {
        try {
          await api.deleteTask(id)
          await this.fetchTasks()
        } catch (err) {
          alert('Ошибка при удалении задачи')
          console.error(err)
        }
      }
    }
  }
}
</script>

<style scoped>
.tasks-page {
  padding: 20px 0;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.page-header h1 {
  margin: 0;
  font-size: 32px;
  color: white;
  font-weight: 700;
}

.filters-section {
  margin-bottom: 30px;
}

.filters-section h3 {
  margin-bottom: 15px;
  font-size: 18px;
}

.filters {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}

.filter-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.filter-group label {
  font-weight: 500;
  margin: 0;
}

.filter-select {
  padding: 8px 12px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  font-size: 14px;
  min-width: 200px;
  background-color: #f5f5f5;
  color: #333;
}

.filter-group label {
  color: #333;
}
</style>

