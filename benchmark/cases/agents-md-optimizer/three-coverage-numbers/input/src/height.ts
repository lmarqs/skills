import { stations } from './stations.generated.js';

const HOUR = 3_600_000;

export type Station = keyof typeof stations;

export function height(station: Station, at: Date): number {
  const { mean, terms } = stations[station];
  const startOfYear = new Date(at.getFullYear(), 0, 1);
  const hours = (at.getTime() - startOfYear.getTime()) / HOUR;
  return terms.reduce<number>(
    (sum, { amplitude, speed, phase }) =>
      sum + Math.round(amplitude * Math.cos(((speed * hours - phase) * Math.PI) / 180)),
    mean,
  );
}
