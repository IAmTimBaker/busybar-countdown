import manifest from "./appmeta/manifest.json";
import { toAscii } from "./text";
import { THEMES, type Theme } from "./themes";
import { isRealDate, momentOf, parseOffset, type Wall } from "./when";

const DAYS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

export type CountdownEvent = {
  readonly theme: Theme;
  /** False in the Simple style, which holds the scenes still until the finish. */
  readonly animated: boolean;
  readonly name: string;
  /** As people read it: "Fri, Jan 1, 2027 at 12:00 AM". */
  readonly date: string;
  /** In ms since 1970, or undefined when the date does not exist. */
  readonly at: number | undefined;
};

async function get(path: string) {
  const res = await fetch(`http://localhost/api/${path}`);
  if (!res.ok) throw new Error(`${path}: HTTP ${res.status}`);
  return res.json();
}

function describe(wall: Wall): string {
  const day = DAYS[new Date(Date.UTC(wall.year, wall.month - 1, wall.day)).getUTCDay()];
  const minute = wall.minute < 10 ? `0${wall.minute}` : `${wall.minute}`;
  const time = `${wall.hour % 12 || 12}:${minute} ${wall.hour < 12 ? "AM" : "PM"}`;
  return `${day}, ${MONTHS[wall.month - 1]} ${wall.day}, ${wall.year} at ${time}`;
}

/** The event from the app's settings, with its time read on the clock of the bar's time zone. */
export async function loadEvent(): Promise<CountdownEvent> {
  const { values } = await get(`apps/settings?app_id=${manifest.id}`);
  const zone = await get("time/timezone");
  const theme = THEMES.find((one) => one.id === values.theme) ?? THEMES[THEMES.length - 1]!;
  const time = String(values.time).split(":").map(Number);
  const wall: Wall = {
    year: Number(values.year), month: Number(values.month), day: values.day,
    hour: time[0]!, minute: time[1]!, second: time[2] ?? 0,
  };
  const real = isRealDate(wall);
  return {
    theme,
    animated: values.style !== "simple",
    name: toAscii(values.name) || theme.label,
    date: real ? describe(wall) : `${MONTHS[wall.month - 1]} ${wall.day}, ${wall.year}`,
    at: real ? momentOf(wall, { name: zone.name, offsetMin: parseOffset(zone.offset) }, Date.now()) : undefined,
  };
}
