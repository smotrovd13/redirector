<template>
  <UModal v-bind="modal">
    <template #body>
      Вы действительно
      хотите удалить элемент?
    </template>

    <template #footer>
      <UButton
        label="Да"
        @click="onClose(true)"
        v-bind:variant="'link'"
      />

      <UButton
        label="Нет"
        @click="onClose(false)"
        v-bind:variant="'link'"
      />
    </template>
  </UModal>
</template>

<script setup lang="ts">
  const modal = useUI.modal({
    ui: {
      body: `
        text-sm
        text-muted
      `,
      content: `
        divide-y-0
      `
    },
    title: 'Предупреждение',
    class: '[&]:max-w-[450px]',
  });

  const onClose = (value: boolean) => {
    emit('close', value);
  };

  const emit = defineEmits<{ close: [boolean] }>();
</script>