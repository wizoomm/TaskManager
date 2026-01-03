<template>
  <div class="home-page">
    <div class="welcome-content">
      <p class="welcome-text">Добро пожаловать в</p>
      <h1 class="main-title">TASK MANAGER</h1>
      <div class="cta">
        <router-link :to="{ name: 'tasks' }" class="btn btn-large">
          Перейти к задачам
        </router-link>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Home'
}
</script>

<style scoped>
.home-page {
  padding: 40px 20px;
  min-height: calc(100vh - 200px);
  display: flex;
  align-items: flex-start;
  justify-content: flex-start;
}

.welcome-content {
  text-align: left;
  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
}

.welcome-text {
  font-size: 18px;
  color: white;
  margin-bottom: 20px;
  font-weight: 400;
}

.main-title {
  font-size: 200px;
  font-weight: 700;
  color: white;
  margin: 0 0 40px 0;
  letter-spacing: 2px;
  text-transform: uppercase;
  line-height: 1;
}

.cta {
  margin-top: 40px;
}

.btn-large {
  padding: 15px 40px;
  font-size: 18px;
  background-color: white;
  color: #2c2c2c;
  border-radius: 8px;
  border: 1px solid #2c2c2c;
  text-decoration: none;
  display: inline-block;
  font-weight: 500;
}

.btn-large:hover {
  background-color: #f5f5f5;
  transform: translateY(-2px);
}
</style>

