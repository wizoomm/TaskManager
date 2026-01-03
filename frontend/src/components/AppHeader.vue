<template>
  <header class="app-header">
    <div class="container">
      <nav class="navbar">
        <router-link to="/" class="logo">
          <h1>TASK MANAGER</h1>
        </router-link>
        <ul class="nav-links">
          <li>
            <router-link to="/" class="nav-link">Главная</router-link>
          </li>
          <li>
            <router-link to="/tasks" class="nav-link">Задачи</router-link>
          </li>
          <li>
            <router-link :to="{ name: 'task-create' }" class="nav-link">
              Создать задачу
            </router-link>
          </li>
        </ul>
      </nav>
    </div>
  </header>
</template>

<script>
export default {
  name: 'AppHeader'
}
</script>

<style scoped>
.app-header {
  background-color: #fff;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  padding: 15px 0;
}

.navbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo {
  text-decoration: none;
  color: #333;
}

.logo h1 {
  font-size: 24px;
  font-weight: 700;
  letter-spacing: 0.5px;
  margin: 0;
}

.nav-links {
  display: flex;
  list-style: none;
  gap: 20px;
  align-items: center;
  margin: 0;
  padding: 0;
}

.nav-link {
  text-decoration: none;
  color: #333;
  font-weight: 500;
  padding: 8px 16px;
  border-radius: 8px;
  transition: background-color 0.3s;
}

.nav-link:hover {
  background-color: #f0f0f0;
}

.nav-link.btn {
  color: #333;
  padding: 10px 20px;
}

.nav-link.btn:hover {
  opacity: 0.9;
}
</style>

