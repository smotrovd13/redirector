<template>
  <UModal v-bind="modal">
    <template #body>
      <div
        class="prose"
        v-html="markdown(value)"
      />
    </template>
  </UModal>
</template>

<script setup lang="ts">
  import {
    marked
  } from 'marked';

  const props = 
  defineProps<{
    title: string
    value: string
  }>();

  const markdown = (
    value: string
  ) => marked.parse(value);

  const modal = useUI.modal({
    title: 
      props.title,
    class: `
      [&]:max-w-[850px]
    `,
    ui: {
      body: `
        [&]:px-3 [&]:py-5
        [&::-webkit-scrollbar]:hidden   
        mask-b-from-90% mask-b-to-100%
      `
    }
  });
</script>