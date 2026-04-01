import type { 
  Component
} from 'vue';

import type { 
  ToastProps,
  ModalProps
} from '@nuxt/ui';

import { format } from 'date-fns';
import { twJoin } from 'tailwind-merge';

import { useBreakpoints } from '@vueuse/core';
import { breakpointsTailwind } from '@vueuse/core';

export const useDate = (
  date: number, 
  pattern: string = 'dd.MM.yyyy'
) => {
  return format(new Date(date), pattern);
}

///////////

const points = useBreakpoints(
  breakpointsTailwind
);

export const isTablet = computed(
  () => points.smaller('lg').value
);

export const isMobile = computed(
  () => points.smaller('sm').value
);

///////////

export const useModal = (
  page: Component
) => useOverlay().create(page)

///////////

export const useRUB = (
  value: number = 0,
  digits: number = 6
) => {
  const ru = 'ru-RU';
  const style = 'currency'
  return new Intl.NumberFormat(ru, {
    style: style,
    currency: 'RUB',
    roundingMode: 'trunc',
    minimumFractionDigits: 2,
    maximumFractionDigits: digits,
  }).format(value)
}

///////////

export const useUI = {
  toast: (props: ToastProps = {}) => {
    const { class: _class, ...other } = props;

    return {
      class: twJoin(
        _class, isMobile.value && 'dark'
      ),
      close: false,
      ...other,
    }
  },
  modal: (props: ModalProps = {}) => {
    const { class: _class, ...other } = props;

    return {
      class: twJoin(
        _class, isMobile.value && 'dark'
      ),
      dismissible: !isMobile.value,
      ...other,
    }
  }
}