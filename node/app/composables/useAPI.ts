import type {
  UseFetchOptions
} from 'nuxt/app';

import { v4 } from 'uuid';

export const useAPI = <T>(
  url: string | (() => string),
  options?: UseFetchOptions<T>,
) => {  
  return useFetch(url, {
    key: v4(),
    ...options,
    $fetch: useNuxtApp().$api
  })
}
