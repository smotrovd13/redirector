<template>
  <div class="page">

    <div class="header">
      <UButton
        icon="lucide:door-open"
        v-on:click="LogOut()"
      />

      <span class="title">
        REDIRECTOR
      </span>
    </div>

    <div class="toolbar">
      <span class="title">
        Баланс
      </span>

      <UButton
        icon="lucide:coins"
        v-on:click="onPay()"
        v-bind:label="total"
      />
    </div>

    <div class="card-usage">
      <div
        v-for="
          (value, key) 
          in model(usage)
        "
      >
        <span class="label">
          {{ label(key) }}
        </span>

        <span class="value">
          {{ useRUB(value) }}
        </span>
      </div>
    </div>

    <div class="toolbar">
      <span class="title">
        Ключи API
      </span>

      <UButton
        label="ДОБАВИТЬ"
        v-on:click="onOpenKey()"
        v-bind:icon="'lucide:rotate-ccw-key'"
      />
    </div>
    
    <div class="card-keys">
      <UAccordion 
        v-model="tab"
        v-if="keys?.items.length"
        v-bind:items="keys?.items"
      >

        <template #default="{ item }">
          <span class="left">
            <UIcon
              class="arrow"
              name="lucide:circle-chevron-right"
            />

            <span class="title">
              {{ item.name }}
            </span>
          </span>
        </template>

        <template #trailing="{ item }">
          <span class="right">
            <UButton
              icon="lucide:settings"
              v-on:click.stop="onOpenKey(
                item as KeysType
              )"
            />
          </span>
        </template>

        <template #body="{ item }">
          <div class="card-usage">
            <div 
              v-for="
                (value, key) 
                in model(item?.usage)
              "
            >
              <span class="label">
                {{ label(key) }}
              </span>

              <span class="value">
                {{ useRUB(value) }}
              </span>
            </div>
          </div>
        </template>

      </UAccordion>

      <template v-if="!keys?.items.length">
        <UEmpty
          class="mt-5"
          v-bind:icon="'assets:box'"
          v-bind:title="'Список ключей пустой'"
          v-bind:description="'Добавьте ключ для доступа к API'"
        />
      </template>
    </div>

  </div>
</template>

<script setup lang="ts">
  import PageKeys from './keys/page.vue';
  import PagePays from './pays/page.vue';

  definePageMeta({
    middleware: 'auth'
  });

  useSeoMeta({
    ogTitle: `
      REDIRECTOR
    `.trim(),
    ogDescription: `
      Предоставляем доступ 
      к AI для работы по API
    `.trim()
  });

  const model = (
    value: KeysType
  ) => Usage.parse(
    {...value}
  );

  const tab = ref('-1');

  const onPay = () => {
    useModal(PagePays).open();
  };

  const total = computed(() => 
    useRUB(balance.value?.total, 2)
  );
  
  const label = (key: string) => 
    //@ts-ignore
    Usage.shape[key].description;
  ;

  const { 
    data: keys, 
    refresh: refresh,
  } = await useAPI<any>(
    '/keys', {
      async onResponse({ response }) {
        if (response.ok) {
          await Promise.all(
            (response._data?.items || []).map(
              async (item: KeysType) =>
            {
              const { data } = await useAPI<any>(
                `/transactions/usage?key=${item.token}`
              );
              item.usage = Usage.parse({...data.value});
            })
          );
        }
      }
    }
  );

  const { data: usage } = await useAPI<any>(
    '/transactions/usage'
  );

  const { data: balance } = await useAPI<any>(
    '/transactions/balance'
  );

  const onOpenKey = async (model?: KeysType) => {
    tab.value = '-1';

    const modal = useModal(
      PageKeys
    );

    const page = modal.open({ model });
    const data = await page.result;
    data && refresh();
  }
</script>

<style scoped>
  @reference 'tailwindcss';

  .page {
    @apply select-none;

    @media (width <= 40rem) {
      @apply p-0;
    }
  }

  /* ////////////// */

  :deep(.header) {
    @apply flex flex-row;

    & .title {
      @apply w-full text-center;
    }

    & button {
      @apply text-[var(--ui-text-toned)];
    }
  }

  /* ////////////// */

  :deep(.toolbar) {
    @apply flex flex-row flex-nowrap;
    @apply justify-between items-center;

    & button {
      @apply w-[135px];
      @apply justify-center;
      @apply text-[var(--ui-text-toned)];
    }

    & .title {
      @apply text-xl font-bold;
      @apply text-[var(--ui-text-highlighted)];
    }
  }

  /* ////////////// */

  :deep(.card-usage) {
    & > div {
      @apply py-3;
      @apply flex flex-row;
      @apply justify-between;
      @apply text-sm font-medium;
      @apply text-[var(--ui-text-muted)];
      @apply border-[var(--ui-text-accented)];
      @apply border-dashed border-b last:border-b-0;
    }
  }

  /* ////////////// */

  :deep(.card-keys) {
    @apply h-full w-full overflow-auto;
    @apply [&::-webkit-scrollbar]:hidden;

    & > div {
      & > div {
        @apply border-dashed;
      }
    }

    & .left {
      @apply flex gap-2;
      @apply items-center;

      & .title {
        @apply text-base font-semibold;
        @apply text-[var(--ui-text-toned)];
      }

      & .arrow {
        @apply size-5;
        @apply text-[var(--ui-text-muted)];
        @apply duration-200 transition-transform;
        @apply [&]:group-data-[state=open]:rotate-90;
      }
    }

    & .right {
      @apply ml-auto;

      & button {
        @apply text-[var(--ui-text-toned)];
      }
    }
  }

  /* ////////////// */
</style>