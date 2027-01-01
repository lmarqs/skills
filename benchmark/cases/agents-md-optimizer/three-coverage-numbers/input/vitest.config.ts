import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    coverage: {
      include: ['src/**'],
      exclude: ['src/stations.generated.ts'],
      thresholds: { lines: 70, branches: 70 },
    },
  },
});
