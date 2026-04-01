import { z } from 'zod';

export const Usage = z.object({
  today: z.number().default(0).describe('Сегодня'),
  yesterday: z.number().default(0).describe('Вчера'),
  last_3_days: z.number().default(0).describe('Последние 3 дня'),
  last_7_days: z.number().default(0).describe('Последние 7 дней'),
  last_30_days: z.number().default(0).describe('Последние 30 дней'),
  last_90_days: z.number().default(0).describe('Последние 90 дней'),
});

export type UsageType = z.infer<typeof Usage>;