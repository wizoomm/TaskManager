import { createRouter, createWebHistory } from 'vue-router'
import Home from '../pages/Home.vue'
import TasksList from '../pages/TasksList.vue'
import TaskCreate from '../pages/TaskCreate.vue'
import TaskEdit from '../pages/TaskEdit.vue'
import NotFound from '../pages/NotFound.vue'

const routes = [
  {
    path: '/',
    name: 'home',
    component: Home
  },
  {
    path: '/tasks',
    name: 'tasks',
    component: TasksList
  },
  {
    path: '/tasks/new',
    name: 'task-create',
    component: TaskCreate
  },
  {
    path: '/tasks/:id/edit',
    name: 'task-edit',
    component: TaskEdit,
    props: true
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'not-found',
    component: NotFound
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router

