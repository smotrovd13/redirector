<template>
  <UModal v-bind="modal">
    <template #body>
      <UForm>

        <UFormField label="Сумма">
          <UInputNumber
            locale="ru-RU"
            v-model="model.amount"
            v-bind:format-options="{
              minimumFractionDigits: 2,
              maximumFractionDigits: 2,
            }"
            v-bind:placeholder="'1 000,00'"
          />
        </UFormField>

      </UForm>
    </template>

    <template #footer>
      <UButton
        color="info"
        label="ПОПОЛНИТЬ"
        v-on:click="onRecord()"
      />
    </template>
  </UModal>
</template>

<script setup lang="ts">
  const model = ref(
    Payments.parse({})
  );

  const onRecord = async () => {
    const data = await model.value.record();
    const url = data.value.confirmation;
    emit('close', true);

    window.open(
      url.confirmation_url, '_self'
    );
  };

  const modal = useUI.modal({
    class: '[&]:max-w-[450px]',
    title: 'Пополнение баланса',
  });

  const emit = defineEmits<{ close: [boolean] }>();
</script>