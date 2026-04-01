import { z } from 'zod';

export const Payments = base.extend({
  amount: z.number(),
}).partial().transform((data) => ({
  ...data,
  async record() {
    const model = ({...this} as any);
    const { data } = await useAPI<any>(
      '/payments/create', {
        body: model,
        method: 'post'
      }
    );
    return data;
  }
}));

export type PaymentsType = z.infer<typeof Payments>;