<template>
  <div class="page">
    
    <UForm v-on:submit="model.useReset()">
      <div class="header">
        <span class="title">
          RESET
        </span>

        <span class="sub-title">
          Сброс пароля пользователя
        </span>
      </div>

      <UFormField label="Email">
        <UInput
          v-model="model.email"
        />
      </UFormField>

      <UButton
        type="submit"
        icon="lucide:rotate-cw"
        v-bind:label="'Сменить'"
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
    Reset.parse({})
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