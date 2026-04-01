<template>
  <UTabs
    v-bind:ui="tabs"
    v-bind:items="items"
  >

    <template #about>
      <Tab1/>
    </template>

    <template #code>
      <Tab2/>
    </template>

    <template #price>
      <Tab3/>
    </template>

    <template #contacts>
      <Tab4/>
    </template>
    
  </UTabs>
</template>

<script setup lang="ts">
  import type { 
    TabsItem 
  } from '@nuxt/ui';

  import Tab1 from './tabs/tab1.vue';
  import Tab2 from './tabs/tab2.vue';
  import Tab3 from './tabs/tab3.vue';
  import Tab4 from './tabs/tab4.vue';

  const tabs = {
    root: `
      w-full h-full
    `,
    content: `
      w-full h-full overflow-auto
      [&::-webkit-scrollbar]:hidden
      mask-b-from-80% mask-b-to-100%
    `
  }

  const items: 
  TabsItem[] = [
    {
      slot: 'about',
      label: 'Главная',
    },
    {
      slot: 'code',
      label: 'Примеры',
    },
    {
      slot: 'price',
      label: 'Тарифы',
    },
    {
      slot: 'contacts',
      label: 'Контакты',
    },
  ];
</script>