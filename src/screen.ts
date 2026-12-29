import manifest from "./appmeta/manifest.json";
import { drawDigits, type Part } from "./digits";
import type { Theme } from "./themes";

const API = "http://localhost/api/display/draw";
const WHITE = "#FFFFFFFF";
const GREY = "#A8A8A8FF";
const NIGHT = "#06041C";
const CLOCK = ["#FFFFFF", "#C8D4F0"] as const;
/** The words and digits stand to the right of the scene's picture. */
const LEFT = 17;
const WIDTH = 72 - LEFT;

type Element = { id: string; type: string; [key: string]: unknown };

/** What is on the displays, by element id. */
let shown: Record<string, string> = {};

async function send(method: string, body: object) {
  const res = await fetch(API, { method, body: JSON.stringify({ application_name: manifest.id, ...body }) });
  if (!res.ok) throw new Error(`screen: HTTP ${res.status}`);
}

/** Shows exactly these elements, and sends only what changed. `blink` also blinks the bar's light in that color. */
async function show(elements: Element[], blink?: string) {
  const next: Record<string, string> = {};
  for (const element of elements) next[element.id] = JSON.stringify(element);
  const gone = Object.keys(shown).filter((id) => !(id in next));
  const changed = elements.filter((element) => shown[element.id] !== next[element.id]);
  if (blink && !changed.length) changed.push(elements[0]!);
  // Until everything has arrived, what the displays show is unknown. A running BUSY timer, for one, owns the screen
  // and refuses drawings; the next successful call then draws everything again.
  shown = {};
  if (gone.length) await send("DELETE", { element_ids: gone });
  if (changed.length) await send("POST", { priority: 50, elements: changed, ...(blink ? { led_notification_color: blink } : {}) });
  shown = next;
}

/** A full-screen animation that the bar plays by itself, or one frame of it. Everything else is drawn on top of it. */
function scene(name: string, animated: boolean): Element {
  return {
    id: `${animated ? "scene" : "still"}_${name}`, type: "animation", path: `animations/${name}.anim`,
    section: animated ? "default" : "still", loop: animated, x: 0, y: 0, z_index: 0,
  };
}

function line(id: string, text: string, font: string, color: string, x: number, y: number, width: number): Element {
  return {
    id, type: "text", text, font, color, x, y, width, align: "top_left",
    z_index: 2, scroll_rate: 900, scroll_start_delay: 2000, scroll_repeat_delay: 2000,
  };
}

/** Words with a drop shadow. Both copies scroll in step. */
function shaded(id: string, text: string, font: string, color: string, shade: string, x: number, y: number, width: number) {
  const top = line(id, text, font, color, x, y, width);
  return [{ ...top, id: `${id}_shade`, color: `${shade}FF`, x: x + 1, y: y + 1, z_index: 1 }, top];
}

const back = (element: Element): Element => ({ ...element, display: "back" });

function backSide(theme: Theme, name: string, big: string, date: string): Element[] {
  return [
    back(line("back_theme", theme.label.toUpperCase(), "small", GREY, 4, 4, 140)),
    back(line("back_name", name, "bold", WHITE, 4, 16, 140)),
    back(line("back_big", big, "extra_large", WHITE, 4, 36, 140)),
    back(line("back_date", date, "small", GREY, 4, 62, 140)),
  ];
}

const two = (n: number) => (n < 10 ? `0${n}` : `${n}`);

export function showCountdown(theme: Theme, animated: boolean, name: string, date: string, seconds: number) {
  const days = Math.floor(seconds / 86400);
  const hours = Math.floor(seconds / 3600) % 24;
  const minutes = Math.floor(seconds / 60) % 60;
  const clock = `${two(hours)}:${two(minutes)}`;
  const parts: Part[] = [];
  if (days) parts.push({ text: `${days}d`, colors: theme.days });
  // Past 999 days there is no room for the seconds.
  parts.push({ text: days > 999 ? clock : `${clock}:${two(seconds % 60)}`, colors: days ? CLOCK : theme.days });
  const big = days ? `${days} ${days === 1 ? "day" : "days"}` : clock;
  return show([
    scene(theme.id, animated),
    ...shaded("name", name, "small", WHITE, theme.shade, LEFT, -1, WIDTH),
    { id: "left", type: "xpmbitmap", x: LEFT, y: 8, z_index: 2, data: drawDigits(parts, theme.shade) },
    ...backSide(theme, name, big, date),
  ]);
}

/** The fireworks always move, in the Simple style too. */
export function showDone(theme: Theme, name: string, date: string, justNow: boolean) {
  // Without a width the words are centered on x. A name too long for the display scrolls instead.
  const middle = (element: Element): Element => {
    const { width, ...rest } = element;
    return name.length > 14 && element.id !== "done" && element.id !== "done_shade"
      ? { ...element, x: (element.x as number) - 36 }
      : { ...rest, align: "top_mid" };
  };
  return show([
    scene("fireworks", true),
    ...shaded("name", name, "small", WHITE, NIGHT, 36, -1, 72).map(middle),
    ...shaded("done", theme.done, "condensed", `${theme.days[0]}FF`, NIGHT, 36, 6, 72).map(middle),
    ...backSide(theme, name, theme.done, date),
  ], justNow ? `${theme.days[1]}FF` : undefined);
}

export function showMessage(theme: Theme, animated: boolean, top: string, bottom: string) {
  return show([
    scene(theme.id, animated),
    ...shaded("name", top, "small", WHITE, theme.shade, LEFT, -1, WIDTH),
    ...shaded("done", bottom, "small", GREY, theme.shade, LEFT, 7, WIDTH),
    back(line("back_name", top, "bold", WHITE, 4, 16, 140)),
    back(line("back_date", bottom, "small", GREY, 4, 62, 140)),
  ]);
}
