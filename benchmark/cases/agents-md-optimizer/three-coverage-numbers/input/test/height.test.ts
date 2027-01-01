import { expect, test } from 'vitest';

import { height } from '../src/index.js';

test('gives whole millimetres', () => {
  expect(Number.isInteger(height('harbour', new Date('2026-06-01T23:30:00Z')))).toBe(true);
});
