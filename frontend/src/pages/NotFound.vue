<template>
  <div class="not-found-page">
    <div class="container">
      <LayoutCard>
        <div class="not-found-content">
          <h1>404</h1>
          <h2>Страница не найдена</h2>
          <p>Извините, запрашиваемая страница не существует.</p>
          <router-link to="/" class="btn btn-primary">Вернуться на главную</router-link>
        </div>
      </LayoutCard>
    </div>
  </div>
</template>

<script>
import LayoutCard from '../components/LayoutCard.vue'

export default {
  name: 'NotFound',
  components: {
    LayoutCard
  }
}
</script>

<style scoped>
.not-found-page {
  padding: 40px 20px;
  min-height: calc(100vh - 140px);
  display: flex;
  align-items: center;
  justify-content: center;
}

.not-found-page .container {
  width: 100%;
  max-width: 600px;
}

.not-found-content {
  text-align: center;
  padding: 60px 20px;
}

.not-found-content h1 {
  font-size: 120px;
  font-weight: bold;
  color: #555;
  margin: 0;
  line-height: 1;
}

.not-found-content h2 {
  font-size: 32px;
  margin: 20px 0;
  color: white;
}

.not-found-content p {
  font-size: 18px;
  color: #ccc;
  margin-bottom: 30px;
}

.not-found-content .btn {
  padding: 12px 30px;
  font-size: 16px;
}
</style>

