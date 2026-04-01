<template>
  <UModal v-bind="modal">
    <template #body>
      <UForm>

        <UFormField 
          v-bind:label="'Имя'"
          v-bind:required="true"
        >
          <UInput 
            v-model="model.name"
          />
        </UFormField>

        <UFormField 
          v-bind:label="'Ключ'"
          v-bind:required="false"
        >
          <UInput
            disabled
            type="password"
            v-model="model.token"
            placeholder="<Доступен после записи>"
          >
            <template #trailing v-if="model.token">
              <UButton
                size="sm"
                icon="lucide:copy"
                v-on:click="onCopy()"
                v-bind:variant="'link'"
              />
            </template>
          </UInput>
        </UFormField>

        <template v-if="isMobile">
          <UAlert
            class="mt-6"
            v-bind:icon="
              'lucide:terminal'
            "
            v-bind:title="
              'Документация API'
            "
            v-bind:description="
              'Подробная инструкция и примеры \
              по использованию доступны с компьютера'
            "
          />
        </template>
      </UForm>
    </template>

    <template #footer>
      <UButton
        color="error"
        v-if="model.id"
        v-on:click="onDelete()"
        v-bind:icon="'lucide:trash-2'"
      />

      <UButton
        color="info"
        label="ЗАПИСАТЬ" 
        v-on:click="onRecord()"
      />
    </template>
  </UModal>
</template>

<script setup lang="ts">
  import {
    useClipboard
  } from '@vueuse/core';

  import Delete from '~/components/Delete.vue';

  const { 
    copy
  } = useClipboard();

  const toast = useToast();

  const props = defineProps<{
    model?: KeysType
  }>();

  const model = ref(
    Keys.parse({...props.model})
  );
  
  const onCopy = async () => {
    toast
    .clear();

    await copy(
      model.value.token || ''
    );
    
    toast.add({
      color: 'success',
      ...useUI.toast({
        icon: 'lucide:clipboard-copy',
        title: 'Системное уведомление',
        description: 'Ключ успешно скопирован',
      })
    });
  };

  const onRecord = async () => {
    const data = await model.value.record();
    data.value && emit('close', true);
  }

  const onDelete = async () => {
    const modal = useModal(
      Delete
    );
    const page = modal.open();
    const data = await page.result;

    data && await model.value.delete();
    data && emit('close', true);
  };

  const modal = useUI.modal({
    title: 'Ключ API',
    class: '[&]:max-w-[550px]'
  });

  const emit = defineEmits<{ close: [ boolean ] }>();
</script>