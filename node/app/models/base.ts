import { z } from 'zod';

export const base = z.object({
  id: z.string(),
  created_at: z.number(),
  updated_at: z.number(),
}).partial();