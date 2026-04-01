export default defineNuxtRouteMiddleware(async (to, from) => {  
  const user = useState(
    'user'
  );
  const auth = useCookie(
    'Token', { 
      readonly: true
    }
  );
  if (auth.value == undefined) {
    return navigateTo('/signin');
  };
  const { data } = await useAPI(
    '/auth'
  );
  if (data.value == undefined) {
    return navigateTo('/signin');
  };
  data.value && (user.value = data.value);
});