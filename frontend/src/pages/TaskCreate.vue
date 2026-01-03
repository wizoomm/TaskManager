<template>
  <div class="task-create-page">
    <div class="container">
      <TaskForm @submit="handleSubmit" @cancel="handleCancel" />
    </div>
  </div>
</template>

<script>
import TaskForm from '../components/TaskForm.vue'
import api from '../services/api'

export default {
  name: 'TaskCreate',
  components: {
    TaskForm
  },
  methods: {
    async handleSubmit(taskData) {
      try {
        await api.createTask({
          ...taskData,
          status: 'pending'
        })
        this.$router.push({ name: 'tasks' })
      } catch (err) {
        alert('Ошибка при создании задачи: ' + (err.message || 'Неизвестная ошибка'))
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
.task-create-page {
  padding: 20px 0;
}
</style>

