export default defineNuxtPlugin((app) => {
  const toast = useToast();
  const config = useRuntimeConfig();

  const api = $fetch.create({
    baseURL:
      config.public.api
    ,
    onRequest ({ options }) {
      const auth 
      = useCookie(
        'Token'
      );

      if (auth.value) {
        options.headers.set(
          'Token', auth.value
        );
      };
    },
    onRequestError() {
      toast.
      clear();

      toast.add({
        color: 'error',
        ...useUI.toast({
          icon: 'lucide:wifi-off',
          title: 'Нет соединения с сервером',
          description: 'Проверьте соединение и попробуйте позже'
        })
      });
    },
    async onResponseError ({ response }) {
      toast.
      clear();
      
      if (response.status == 403) {
        navigateTo(
          '/signin'
        );

        toast.add({
          color: 'error',
          ...useUI.toast({
            icon: 'lucide:user-lock',
            title: 'Ошибка авторизации',
            description: 'Проверьте введенные данные'
          })
        });
      } else if (response.status == 422) {
        toast.add({
          color: 'error',
          ...useUI.toast({
            icon: 'lucide:clipboard-pen',
            title: 'Ошибка при заполнении',
            description: response?._data?.detail
          })
        });
      } else {
        toast.add({
          color: 'error',
          ...useUI.toast({
            icon: 'lucide:server-off',
            title: 'Ошибка на сервере',
            description: response?._data?.detail
          })
        });
      }
    },
  })

  return {
    provide: {
      api
    }
  }
})
