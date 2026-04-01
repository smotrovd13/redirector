<template>
  <div class="page">

    <UForm v-on:submit="model.useSignIn()">
      <div class="header">
        <span class="title">
          REDIRECTOR
        </span>
      </div>

      <UFormField label="Email">
        <UInput
          v-model="model.email"
        />
      </UFormField>

      <UFormField label="Password">
        <template #hint>
          <ULink 
            to="/reset" 
            tabindex="-1"
          >
            Забыли пароль
          </ULink>
        </template>

        <template #default>
          <UInput
            v-model="model.password"
            v-bind:type="show ? 'text' : 'password'"
          >
            <template #trailing>
              <UButton
                size="md"
                variant="link"
                :tabindex="-1"
                v-on:click="show =! show"
                v-bind:icon="show ? 'lucide:eye-off' : 'lucide:eye'"
              />
            </template>
          </UInput>
        </template>
      </UFormField>

      <UButton
        type="submit"
        v-bind:icon="icon"
        v-bind:label="'Войти'"
        v-bind:loading-auto="true"
      />
    </UForm>

    <USeparator 
      label="ИЛИ"
    />

    <ULink to="/signup">
      Регистрация
    </ULink>

  </div>
</template>

<script setup lang="ts">
  const show = ref(
    false
  );
  const icon = ref(
    'lucide:door-open'
  );
  const route = useRoute();

  const model = ref(
    SignIn.parse(route.query)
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
</style>x