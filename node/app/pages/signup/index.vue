<template>
  <div class="page">
    
    <UForm v-on:submit="model.useSignUp()">
      <div class="header">
        <span class="title">
          SIGNUP
        </span>

        <span class="sub-title">
          Регистрация пользователя
        </span>
      </div>

      <UFormField label="Email">
        <UInput
          v-model="model.email"
        />
      </UFormField>

      <UButton
        type="submit"
        icon="lucide:mail-plus"
        v-bind:label="'Отправить'"
        v-bind:loading-auto="true"
      />
    </UForm>

    <USeparator
      label="ИЛИ"
    />

    <ULink to="/signin">
      Авторизация
    </ULink>

  </div>
</template>

<script setup lang="ts">
  const model = ref(
    SignUp.parse({})
  );
</script>

<style scoped>
  .page {
    @apply items-center;
    @apply justify-center;
  }

  .page > form {
    @apply flex flex-col;
    @apply items-center w-full;
  }
</style>