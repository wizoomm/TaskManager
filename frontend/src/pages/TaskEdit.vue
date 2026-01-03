<template>
  <div class="task-edit-page">
    <div class="container">
      <div v-if="loading" class="loading">Загрузка задачи...</div>
      <div v-else-if="error" class="error">{{ error }}</div>
      <TaskForm
        v-else
        :initial-data="task"
        :is-edit="true"
        @submit="handleSubmit"
        @cancel="handleCancel"
      />
    </div>
  </div>
</template>

<script>
import TaskForm from '../components/TaskForm.vue'
import api from '../services/api'

export default {
  name: 'TaskEdit',
  components: {
    TaskForm
  },
  props: {
    id: {
      type: [String, Number],
      required: true
    }
  },
  data() {
    return {
      task: null,
      loading: false,
      error: null
    }
  },
  mounted() {
    this.fetchTask()
  },
  methods: {
    async fetchTask() {
      this.loading = true
      this.error = null
      try {
        this.task = await api.getTask(this.id)
      } catch (err) {
        this.error = 'Ошибка при загрузке задачи: ' + (err.message || 'Неизвестная ошибка')
        console.error(err)
      } finally {
        this.loading = false
      }
    },
    async handleSubmit(taskData) {
      try {
        await api.updateTask(this.id, taskData)
        this.$router.push({ name: 'tasks' })
      } catch (err) {
        alert('Ошибка при сохранении задачи: ' + (err.message || 'Неизвестная ошибка'))
        console.error(err)
      }
    },
    handleCancel() {
      this.$router.push({ name: 'tasks' })
    }
  }
}
</script>

<style scoped>
.task-edit-page {
  padding: 20px 0;
}
</style>

