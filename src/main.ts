import manifest from "./appmeta/manifest.json";
import { loadEvent, type CountdownEvent } from "./event";
import { showCountdown, showDone, showMessage } from "./screen";

/** How often the settings and the time zone are read again, so that a change shows without a restart. */
const RELOAD_S = 15;

function main() {
  let stopped = false;
  let timer: ReturnType<typeof setTimeout> | undefined;
  let event: CountdownEvent | undefined;
  /** Whether the countdown was running at the last tick: the light blinks only when it ends while people watch. */
  let running = false;
  let lastError = "";

  /** The same trouble every second is told once. */
  const report = (err: unknown) => {
    const text = err instanceof Error ? err.message : String(err);
    if (text !== lastError) console.error(`${manifest.id}: ${text}`);
    lastError = text;
  };

  async function draw(now: number) {
    if (!event) return;
    const { theme, animated, name, date, at } = event;
    if (at === undefined) {
      running = false;
      return showMessage(theme, animated, "No such date", date);
    }
    const left = Math.ceil(at / 1000) - now;
    if (left > 0) {
      await showCountdown(theme, animated, name, date, left);
      running = true;
    } else {
      await showDone(theme, name, date, running);
      running = false;
    }
  }

  async function tick() {
    const now = Math.floor(Date.now() / 1000);
    try {
      if (!event || now % RELOAD_S === 0) event = await loadEvent();
      if (!stopped) await draw(now);
      lastError = "";
    } catch (err) {
      report(err);
    }
    // Just after the next full second, so that the countdown keeps step with other clocks.
    if (!stopped) timer = setTimeout(tick, 1010 - (Date.now() % 1000));
  }

  // Back leaves the app; the other controls do nothing on purpose. The listener also keeps the app open.
  const unbind = listen("input", (input) => {
    if (stopped || input.key !== "back" || input.action !== "short") return;
    stopped = true;
    if (timer !== undefined) clearTimeout(timer);
    // Not from inside the handler: the unbind may end the app on the spot.
    setTimeout(unbind, 0);
  });

  tick();
}

main();
