import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json'
  }
})

export default {
  async getTasks() {
    const response = await api.get('/tasks')
    return response.data
  },
  
  async getTask(id) {
    const response = await api.get(`/tasks/${id}`)
    return response.data
  },
  
  async createTask(taskData) {
    const response = await api.post('/tasks', taskData)
    return response.data
  },
  
  async updateTask(id, taskData) {
    const response = await api.put(`/tasks/${id}`, taskData)
    return response.data
  },
  
  async deleteTask(id) {
    const response = await api.delete(`/tasks/${id}`)
    return response.data
  }
}

