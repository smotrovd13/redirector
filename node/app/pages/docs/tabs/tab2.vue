<template>
  <div class="page">
    <UTree
      class="w-60"
      v-model="active"
      label-key="name"
      v-bind:items="
        items
      "
      v-on:select="
        (_, item: TreeItem) => onSelect(item)
      "
      v-bind:get-key="(item: TreeItem) => item.path"
    />

    <USeparator
      class="h-full"
      orientation="vertical"
    />

    <div
      class="prose"
      v-html="markdown"
    />
  </div>
</template>

<script setup lang="ts">
  import type { 
    TreeItem 
  } from '@nuxt/ui';
  
  import { marked } from 'marked';

  const markdown = ref(
    ''
  );

  const items = ref([
    {
      path: 'api',
      name: 'Начало',
      icon: 'assets:apple',
    },
    {
      name: 'Модели',
      children: [
        {
          name: 'API',
          path: 'text/api',
          icon: 'assets:apple',
        },
        {
          name: 'Claude',
          path: 'text/claude',
          icon: 'assets:claude'
        },
        {
          name: 'Gemini',
          path: 'text/gemini',
          icon: 'assets:gemini'
        },
        {
          name: 'OpenAI',
          path: 'text/openai',
          icon: 'assets:openai'
        },
        {
          name: 'DeepSeek',
          path: 'text/deepseek',
          icon: 'assets:deepseek'
        }
      ],
      defaultExpanded: true,
    },
    {
      name: 'Embedding',
      children: [
        {
          name: 'API',
          icon: 'assets:apple',
          path: 'embedding/api',
        },
        {
          name: 'Gemini',
          icon: 'assets:gemini',
          path: 'embedding/gemini',
        },
        {
          name: 'OpenAI',
          icon: 'assets:openai',
          path: 'embedding/openai',
        },
      ],
      defaultExpanded: true,
    }
  ]);

  const active = ref(
    items.value[0]
  )

  const onSelect = 
    async (item: TreeItem) => 
  {
    if (item.path) {
      const data = await $fetch<any>(
        `/code/${item.path}.md?raw`
      );
      markdown.value = await marked(data);
    }
  }

  onSelect(active.value as TreeItem)
</script>

<style scoped>
  @reference 'tailwindcss';

  .page {
    @apply flex-row;
  }

  .prose {
    @apply px-10 pb-10;
    @apply overflow-auto flex-1;
    @apply [&::-webkit-scrollbar]:hidden;
  }
</style>