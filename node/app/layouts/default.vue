<template>
  <div class="app">
    <div class="main">

      <div class="left">
        <span class="dark">
          <slot></slot>
        </span>
      </div>

      <div class="right">
        <Docs v-if="!isMobile"/>
      </div>
      
    </div>
  </div>
</template>

<script setup lang="ts">
  import Docs from '~/pages/docs/page.vue';

  const toast = useToast();

  if (isMobile.value == true) {
    toast.add({
      color: 'success',
      duration: Number(
        8000
      ),
      ...useUI.toast({
        icon: `
          lucide:monitor-smartphone
        `.trim(),
        title: `
          Документация
        `.trim(),
        description: `
          Документация по API и примеры 
          использования доступны с компьютера
        `.trim(),
      })
    });
  };
</script>

<style scoped>
  @reference 'tailwindcss';

  .app {
    @apply bg-zinc-50;
    @apply w-full h-full p-10;
    @apply flex flex-col flex-1;
    @apply justify-center items-center;

    @media (width <= 40rem) {
      @apply p-0;
    }
  }
  
  .app > .main {
    @apply flex flex-row gap-5;
    @apply h-full max-h-[950px];
    @apply w-full max-w-[1500px];

    @media (width <= 40rem) {
      @apply max-w-none max-h-none;
    }
  }

  .main > .left {
    @apply bg-black;
    @apply h-full w-[400px];
    @apply shrink-0 rounded-2xl p-5;
    @apply shadow-2xl shadow-zinc-300;

    @media (width <= 40rem) {
      @apply w-full rounded-none;
    }

    @media (width <= 64rem) {
      @apply bg-black;
    }
  }

  .main > .right {
    @apply bg-white;
    @apply h-full w-full;
    @apply shrink-1 rounded-2xl p-5;
    @apply shadow-2xl shadow-zinc-300;

    @media (width <= 40rem) {
      @apply hidden rounded-none;
    }
  }
</style>
