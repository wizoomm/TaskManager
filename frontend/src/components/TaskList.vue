<template>
  <div class="task-list">
    <div v-if="loading" class="loading">Загрузка задач...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <template v-else>
      <div v-if="filteredAndSortedTasks.length === 0" class="empty-state">
        <h3>Нет задач</h3>
        <p>Создайте первую задачу, чтобы начать работу</p>
      </div>
      <TaskItem
        v-for="task in filteredAndSortedTasks"
        :key="task.id"
        :task="task"
        @toggle-status="toggleTaskStatus(task)"
        @edit="editTask(task.id)"
        @delete="deleteTask(task.id)"
      />
    </template>
  </div>
</template>

<script>
import TaskItem from './TaskItem.vue'

export default {
  name: 'TaskList',
  components: {
    TaskItem
  },
  props: {
    tasks: {
      type: Array,
      required: true
    },
    statusFilter: {
      type: String,
      default: 'all'
    },
    sortBy: {
      type: String,
      default: 'date'
    },
    loading: {
      type: Boolean,
      default: false
    },
    error: {
      type: String,
      default: null
    }
  },
  emits: ['toggle-status', 'edit', 'delete'],
  computed: {
    filteredTasks() {
      if (this.statusFilter === 'all') {
        return this.tasks
      }
      return this.tasks.filter(task => task.status === this.statusFilter)
    },
    filteredAndSortedTasks() {
      const tasks = [...this.filteredTasks]
      if (this.sortBy === 'date') {
        return tasks.sort((a, b) => new Date(b.created_at) - new Date(a.created_at))
      } else if (this.sortBy === 'alphabet') {
        return tasks.sort((a, b) => a.title.localeCompare(b.title))
      }
      return tasks
    }
  },
  methods: {
    toggleTaskStatus(task) {
      this.$emit('toggle-status', task)
    },
    editTask(id) {
      this.$emit('edit', id)
    },
    deleteTask(id) {
      this.$emit('delete', id)
    }
  }
}
</script>

<style scoped>
.task-list {
  width: 100%;
}
</style>

