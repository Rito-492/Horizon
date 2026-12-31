import { defineCollection } from 'astro:content';
import { digestSchema, readArchive } from './lib/horizon/schema';
export const collections = {
	horizon: defineCollection({
		loader: async () => {
			const root = process.env.HORIZON_DIGESTS ?? 'digests';
			return readArchive(root);
		},
		schema: digestSchema,
	}),
};
