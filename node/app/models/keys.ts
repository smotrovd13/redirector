import { z } from 'zod';

export const Keys = base.extend({
  name: z.string(),
  token: z.string(),
  usage: Usage.optional(),
}).partial().transform((data) => ({
  ...data,
  async delete() {
    const model = ({...this} as any);
    const { data } = await useAPI<any>(
      `/keys/${model.id}`, {
        method: 'delete',
      }
    );
    return data;
  },
  async record() {
    const model = ({...this} as any);
    const { data } = await useAPI<any>(
      '/keys', {
        body: model,
        method: model.id ? 'put' : 'post'
      }
    );
    return data;
  }
}));

export type KeysType = z.infer<typeof Keys>;