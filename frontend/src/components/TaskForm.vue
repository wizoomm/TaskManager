<template>
  <LayoutCard>
    <template #header>
      <h2>{{ isEdit ? 'Редактирование задачи' : 'Создание новой задачи' }}</h2>
    </template>
    
    <form @submit.prevent="handleSubmit" class="task-form">
      <div class="form-group">
        <label for="title">Заголовок <span class="required">*</span></label>
        <input
          id="title"
          v-model.trim="formData.title"
          type="text"
          required
          :class="{ 'error': errors.title }"
          placeholder="Введите заголовок задачи"
        />
        <span v-if="errors.title" class="error-text">{{ errors.title }}</span>
      </div>

      <div class="form-group">
        <label for="description">Описание</label>
        <textarea
          id="description"
          v-model.trim="formData.description"
          placeholder="Введите описание задачи"
        ></textarea>
      </div>

      <div class="form-group">
        <label for="priority">Приоритет</label>
        <select id="priority" v-model="formData.priority">
          <option value="low">Низкий</option>
          <option value="medium">Средний</option>
          <option value="high">Высокий</option>
        </select>
      </div>

      <div class="form-group">
        <label>Категория</label>
        <div class="radio-group">
          <label>
            <input type="radio" v-model="formData.category" value="work" />
            Работа
          </label>
          <label>
            <input type="radio" v-model="formData.category" value="personal" />
            Личное
          </label>
          <label>
            <input type="radio" v-model="formData.category" value="shopping" />
            Покупки
          </label>
          <label>
            <input type="radio" v-model="formData.category" value="other" />
            Другое
          </label>
        </div>
      </div>

      <div class="form-group">
        <label>
          <input type="checkbox" v-model="formData.important" />
          Важная задача
        </label>
      </div>

      <div class="form-actions">
        <button type="submit" class="btn btn-primary">
          {{ isEdit ? 'Сохранить изменения' : 'Создать задачу' }}
        </button>
        <button type="button" @click="$emit('cancel')" class="btn btn-danger">
          Отмена
        </button>
      </div>
    </form>
  </LayoutCard>
</template>

<script>
import LayoutCard from './LayoutCard.vue'

export default {
  name: 'TaskForm',
  components: {
    LayoutCard
  },
  props: {
    initialData: {
      type: Object,
      default: null
    },
    isEdit: {
      type: Boolean,
      default: false
    }
  },
  emits: ['submit', 'cancel'],
  data() {
    return {
      formData: {
        title: '',
        description: '',
        priority: 'medium',
        category: 'work',
        important: false
      },
      errors: {}
    }
  },
  watch: {
    initialData: {
      immediate: true,
      handler(newVal) {
        if (newVal) {
          this.formData = {
            title: newVal.title || '',
            description: newVal.description || '',
            priority: newVal.priority || 'medium',
            category: newVal.category || 'work',
            important: newVal.important || false
          }
        }
      }
    }
  },
  methods: {
    validate() {
      this.errors = {}
      if (!this.formData.title.trim()) {
        this.errors.title = 'Заголовок обязателен для заполнения'
        return false
      }
      return true
    },
    handleSubmit() {
      if (this.validate()) {
        this.$emit('submit', { ...this.formData })
      }
    }
  }
}
</script>

<style scoped>
.task-form {
  max-width: 600px;
}

.required {
  color: #f44336;
}

.error-text {
  color: #f44336;
  font-size: 12px;
  margin-top: 5px;
  display: block;
}

.form-group input.error {
  border-color: #f44336;
}

.form-actions {
  display: flex;
  gap: 10px;
  margin-top: 30px;
}

.form-actions .btn {
  flex: 1;
}
</style>

