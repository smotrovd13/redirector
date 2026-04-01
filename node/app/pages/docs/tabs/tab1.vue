<template>
  <div class="main">
    <div class="left">

      <div class="header">
        <span class="title">
          REDIRECTOR
        </span>

        <UAvatarGroup size="2xl">
          <UAvatar 
            icon="assets:openai"
          />
          <UAvatar 
            icon="assets:gemini"
          />
          <UAvatar 
            icon="assets:claude"
          />
          <UAvatar 
            icon="assets:google"
          />
          <UAvatar 
            icon="assets:deepseek"
          />
        </UAvatarGroup>
      </div>

      <UAlert
        color="info"
        v-bind="alert"
        variant="subtle"
      />

      <div class="features">
        <UTimeline
          size="2xl" :items="items"
        />
      </div>
    </div>

    <div class="right">
      <div
        class="prose"
        v-html="main"
      />
    </div>
  </div>

</template>

<script setup lang="ts">
  import { 
    marked
  } from 'marked';

  import type { 
    AlertProps,
    TimelineItem
  } from '@nuxt/ui';

  const main = await marked(
    await $fetch<any>(
      `/code/main.md?raw`
    )
  );

  const icons = [
    'streamline-cyber-color:wallet-cash',
    'streamline-cyber-color:heart-protect',
    'streamline-cyber-color:business-suitcase-2',
    'streamline-cyber-color:delivery-package-open',
    'streamline-cyber-color:cloud-upload-download-data-transfer',
  ]

  const items: TimelineItem[] = [
    {
      icon: 
        icons[3]
      ,
      title: `
        Доступ к популярным моделям AI
      `,
      description: `
        Поддержка всех топовых 
        LLM с регулярными обновлениями
      `,
    },
    {
      icon: 
        icons[0]
      ,
      title: `
        Самая низкая стоимость в России
      `,
      description: `
        Прозрачное ценообразование с 
        возможностью оплаты в рублях без комиссий
      `,
    },
    {
      icon: 
        icons[4]
      ,
      title: `
        Доступ без использования VPN
      `,
      description: `
        Подключайтесь напрямую из 
        России, сервис доступен всегда и везде
      `,
    },
    {
      icon: 
        icons[1]
      ,
      title: `
        Поддержка протокола OpenAI
      `,
      description: `
        Возможность работать с 
        различными моделями по единому стандарту
      `,
    },
    {
      icon: 
        icons[2]
      ,
      title: `
        Решения для юридических лиц
      `,
      description: `
        Работаем с юридическими лицами, предлагаем 
        все условия для удобного и прозрачного сотрудничества
      `,
    }
  ];

  const alert: AlertProps = {
    ui: {
      icon: `
        size-8
      `,
      root: `
        p-5 gap-5
        rounded-xl items-center 
        font-medium text-highlighted
      `,
    },
    icon: `
      streamline-cyber-color:shield-3
    `.trim(),
    description: `
      После регистрации начисляется 10,00 [RUB]
      хватает ≈120 запросов с контекстом ≈200 токен
    `.trim()
  }
</script>


<style scoped>
  @reference 'tailwindcss';

  .main {
    @apply p-5 pb-20;
    @apply flex gap-8;
    @apply w-full h-auto;

    & .left {
      @apply h-full w-[450px];
      @apply shrink-0 space-y-5;
    }

    & .right {
      @apply h-full w-full;
      @apply shrink-1 space-y-5;
    }
  }

  :deep(.header) {
    @apply relative;
    @apply items-start;
    @apply justify-center;
    
    & > div {
      @apply right-5;
      @apply absolute;

      & > span {
        @apply text-3xl;
      }
    }
  }

  :deep(.features) {
    & span {
      @apply mt-2 text-3xl;
      @apply bg-transparent;
    }
  }
</style>