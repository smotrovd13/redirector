<template>
  <div class="main">
    <div
      class="prose"
      v-html="markdown(about)"
    />
  </div>
</template>

<script setup lang="ts">
  import {
    marked
  } from 'marked';

  import MDC from '../mdc.vue';

  const markdown = (
    value: string
  ) => marked.parse(value);

  const about = await $fetch<any>(
    '/manual/about.md?raw'
  );

  window.onmessage = async (event) => {
    if (event.data == 'terms') {
      const modal = useModal(
        h(MDC, {
          value: await $fetch<any>(
            '/manual/terms.md?raw'
          ),
          title: 'Условия использования'
        })
      );
      const page = modal.open();
    } else if (event.data == 'policy') {
      const modal = useModal(
        h(MDC, {
          value: await $fetch<any>(
            '/manual/policy.md?raw'
          ),
          title: 'Политика конфиденциальности'
        })
      );
      const page = modal.open();
    }
  };
</script>

<style scoped>
  @reference 'tailwindcss';

  .main {
    @apply p-5 gap-5;
    @apply w-full h-full;
    @apply flex flex-col flex-1;
  }
</style>