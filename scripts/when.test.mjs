import assert from "node:assert/strict";
import test from "node:test";
import { isRealDate, momentOf } from "../src/when.ts";

const ZONES = {
  "New York": "America/New_York", "Los Angeles": "America/Los_Angeles", "St Johns": "America/St_Johns", Phoenix: "America/Phoenix",
  London: "Europe/London", Berlin: "Europe/Berlin", Kyiv: "Europe/Kyiv", Tokyo: "Asia/Tokyo", Delhi: "Asia/Kolkata",
  Sydney: "Australia/Sydney", Adelaide: "Australia/Adelaide", Auckland: "Pacific/Auckland",
};

function wallAt(ms, timeZone) {
  const p = {};
  const format = new Intl.DateTimeFormat("en-US", {
    timeZone, hourCycle: "h23", year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric", second: "numeric",
  });
  for (const { type, value } of format.formatToParts(ms)) p[type] = Number(value);
  return p;
}
const offsetAt = (ms, tz) => {
  const w = wallAt(ms, tz);
  return (Date.UTC(w.year, w.month - 1, w.day, w.hour, w.minute, w.second) - ms) / 60000;
};

for (const [name, tz] of Object.entries(ZONES)) {
  test(`${name}: any date seen from any season`, () => {
    for (const from of ["2026-12-29T00:00:00Z", "2027-07-01T00:00:00Z", "2027-10-20T12:00:00Z"]) {
      const now = Date.parse(from);
      const zone = { name, offsetMin: offsetAt(now, tz) };
      for (let ms = Date.parse("2027-01-01T00:30:00Z"); ms < Date.parse("2029-01-01T00:00:00Z"); ms += 5 * 3600000) {
        const got = momentOf(wallAt(ms, tz), zone, now);
        // An hour that the clocks show twice may be read as either one.
        const shown = JSON.stringify(wallAt(got, tz)) === JSON.stringify(wallAt(ms, tz));
        assert.ok(shown, `${from} ${new Date(ms).toISOString()} gave ${new Date(got).toISOString()}`);
      }
    }
  });
}

test("days that do not exist", () => {
  const day = (year, month, d) => isRealDate({ year, month, day: d, hour: 0, minute: 0, second: 0 });
  assert.equal(day(2027, 2, 29), false);
  assert.equal(day(2028, 2, 29), true);
  assert.equal(day(2027, 4, 31), false);
  assert.equal(day(2027, 12, 31), true);
});
