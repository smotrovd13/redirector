<template>
  <div class="main">
    <UAlert
      v-bind="alert"
      variant="outline"
    />

    <UPricingTable
      v-bind:tiers="colums"
      v-bind:sections="models"
    />
  </div>
</template>

<script setup lang="ts">
import type { AlertProps } from '@nuxt/ui';

  const { 
    data
  } = await useAPI<any>(
    '/models'
  );

  const colums = [
    {
      id: 'input',
      title: 'Запрос',
    },
    {
      id: 'output',
      title: 'Ответ',
      highlight: true,
    },
  ];

  const models = computed(() => {
    const models = data
    .value.items || [];

    const filter = 
      (type: string) => 
    (
      models.filter(
        (item: any) => 
        item.type == type
      )
    );

    const features = 
      (type: string) => 
    filter(type).map(
      (item: any) => 
    ({
      title: 
        item.id
      ,
      tiers: {
        null: ' ',

        input: useRUB(item.input_rub),

        output: type != 'embeddings'
        ? useRUB(item.output_rub) : null
      }
    }));

    return [
      {
        id: 'text',
        title: 'Генерация текста',
        features: features('text')
      },
      {
        id: 'embeddings',
        title: 'Embeddings',
        features: features('embeddings')
      }
    ];
  });

  const alert: AlertProps = {
    ui: {
      icon: `
        size-8
      `,
      root: `
        p-5 gap-5
        rounded-xl
        items-center
        text-highlighted
      `
    },
    icon: `
      streamline-cyber-color:shield-3
    `.trim(),
    description: `
      Стоимость указана за 1 миллион токенов
      Стремимся предлагать самые выгодные цены в России
    `.trim()
  }
</script>

<style scoped>
  @reference 'tailwindcss';

  .main {
    @apply p-5 pb-20;
    @apply w-full h-auto gap-5;
    @apply flex flex-col flex-1;
  }

  :deep(table) {
    & tbody th {
      @apply w-full;
    }

    & tbody td {
      @apply min-w-[150px];
    }
    
    @apply w-full table-auto;
  }
</style>