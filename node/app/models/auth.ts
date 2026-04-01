import { z } from 'zod';

export const Reset = base.extend({
  email: z.string().default('')
}).partial().transform((data) => ({
  ...data,
  async useReset() {
    const body: any = {
      ...this
    };
    const toast = useToast();

    const { data } = await useAPI<any>(
      '/auth/reset', { body: body, method: 'post' }
    );

    if (data.value) {
      toast.add({
        close: false,
        color: 'success',
        icon: 'lucide:mail-check',
        title: 'Сброс пароля выполнен',
        description: 'Реквизиты отправлены на почту',
        ui: { root: isMobile.value ? 'dark' : 'light' }
      })
      
      await navigateTo(`/signin?email=${body.email}`);
    }
  }
}));

export type ResetType = z.infer<typeof Reset>;

///////////

export const SignIn = base.extend({
  email: z.string().default(''),
  password: z.string().default('')
}).partial().transform((data) => ({
  ...data,
  async useSignIn() {
    const body: any = {
      ...this
    };
    const user = useState(
      'user'
    );
    const auth = useCookie(
      'Token', { 
        maxAge: 86400 * 365 * 10
      }
    );
    const { data } = await useAPI<any>(
      '/auth/signin', {
        body: body,
        method: 'post'
      }
    );
    data.value && (
      user.value = data.value
    );
    data.value && (
      auth.value = data.value?.token
    );
    data.value && await navigateTo('/');
  }
}));

export type SignInType = z.infer<typeof SignIn>;

///////////

export const SignUp = base.extend({
  email: z.string().default('')
}).partial().transform((data) => ({
  ...data,
  async useSignUp() {
    const body: any = {
      ...this
    };
    const toast = useToast();

    const { data } = await useAPI<any>(
      '/auth/signup', { body: body, method: 'post' }
    );

    if (data.value) {
      toast.add({
        close: false,
        color: 'success',
        icon: 'lucide:mail-check',
        title: 'Регистрация выполнена',
        description: 'Реквизиты отправлены на почту',
        ui: { root: isMobile.value ? 'dark' : 'light' }
      })
      
      await navigateTo(`/signin?email=${body.email}`);
    }
  }
}));

export type SignUpType = z.infer<typeof SignUp>;

///////////

export const LogOut = () => {
  const user = useState(
    'user'
  );

  const auth = useCookie(
    'Token'
  );

  auth.value = undefined;
  user.value = undefined;
  navigateTo('/signin');
}