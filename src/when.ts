/**
 * When the event is, as a moment in time.
 *
 * The bar's own Date uses today's offset from UTC for every date, so in New York a summer event set up in winter would
 * come out an hour off. This adds the daylight saving rules for the zones of the bar's list that follow the US,
 * European, Australian or New Zealand calendar. In any other zone that changes its clocks, the countdown is an hour off
 * until the clocks change, and right from then on.
 */
export type Zone = { readonly name: string; readonly offsetMin: number };
export type Wall = { year: number; month: number; day: number; hour: number; minute: number; second: number };

const MINUTE = 60000;
const DAY = 86400000;

type Rule = "us" | "eu" | "au" | "nz";
const RULES: Record<Rule, readonly string[]> = {
  us: [
    "Adak", "Anchorage", "Inland Empire", "Los Angeles", "San Francisco", "Tijuana", "Denver", "Chicago", "Houston", "Atlanta",
    "Boston", "Miami", "New York", "Philadelphia", "Washington, D.C.", "Halifax", "St Johns",
  ],
  eu: [
    "Azores", "London", "Amsterdam", "Belgrade", "Berlin", "Brussels", "Madrid", "Milan", "Rome", "Sarajevo", "Athens",
    "Helsinki", "Kyiv",
  ],
  au: ["Adelaide", "Hobart", "Sydney"],
  nz: ["Auckland"],
};

function ruleOf(zone: string): Rule | undefined {
  return (Object.keys(RULES) as Rule[]).find((rule) => RULES[rule].indexOf(zone) >= 0);
}

/** The nth Sunday of a month (from 1), or its last one with n = 0, as UTC midnight. Months count from 1. */
function sunday(year: number, month: number, n: number): number {
  if (n === 0) {
    const last = Date.UTC(year, month, 0);
    return last - new Date(last).getUTCDay() * DAY;
  }
  const first = Date.UTC(year, month - 1, 1);
  return first + (((7 - new Date(first).getUTCDay()) % 7) + (n - 1) * 7) * DAY;
}

/** Whether summer time holds at `utc`, in a zone whose winter offset is `winterMin`. */
function isSummer(rule: Rule, utc: number, winterMin: number): boolean {
  const year = new Date(utc + winterMin * MINUTE).getUTCFullYear();
  // `hour` is on the winter clock, except in Europe, where every zone changes at 01:00 UTC.
  const at = (month: number, n: number, hour: number) =>
    sunday(year, month, n) + hour * 60 * MINUTE - (rule === "eu" ? 0 : winterMin * MINUTE);
  if (rule === "us") return utc >= at(3, 2, 2) && utc < at(11, 1, 1);
  if (rule === "eu") return utc >= at(3, 0, 1) && utc < at(10, 0, 1);
  return utc < at(4, 1, 2) || utc >= (rule === "nz" ? at(9, 0, 2) : at(10, 1, 2));
}

/** "2026-02-30" is not a day. */
export function isRealDate(wall: Wall): boolean {
  return wall.day >= 1 && wall.day <= new Date(Date.UTC(wall.year, wall.month, 0)).getUTCDate();
}

/** The moment the clocks in `zone` show `wall`, in ms since 1970. `now` tells whether the zone's offset is a summer one. */
export function momentOf(wall: Wall, zone: Zone, now: number): number {
  const local = Date.UTC(wall.year, wall.month - 1, wall.day, wall.hour, wall.minute, wall.second);
  const rule = ruleOf(zone.name);
  if (!rule) return local - zone.offsetMin * MINUTE;
  const summerNow = isSummer(rule, now, zone.offsetMin - 60);
  const winterMin = zone.offsetMin - (summerNow ? 60 : 0);
  const asWinter = local - winterMin * MINUTE;
  return isSummer(rule, asWinter - 60 * MINUTE, winterMin) ? asWinter - 60 * MINUTE : asWinter;
}

/** "-05:00" as minutes. */
export function parseOffset(text: string): number {
  const match = /^([+-])(\d\d):?(\d\d)$/.exec(text);
  if (!match) throw new Error(`time zone offset: ${text}`);
  return (match[1] === "-" ? -1 : 1) * (Number(match[2]) * 60 + Number(match[3]));
}
