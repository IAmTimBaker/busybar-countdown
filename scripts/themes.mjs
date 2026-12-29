// Checks src/themes.ts and lists the themes on the settings page. Run by `npm run build`.
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { THEMES } from "../src/themes.ts";

const file = new URL("../src/appmeta/settings.json", import.meta.url);
const problems = [];
const ids = new Set();
for (const { id, label, days, shade, done } of THEMES) {
  const check = (ok, text) => ok || problems.push(`${id}: ${text}`);
  check(/^[a-z][a-z0-9_]*$/.test(id) && !ids.has(id), "the id must be new, in lower-case letters, digits and _");
  ids.add(id);
  check(/^[\x20-\x7e]+$/.test(label) && /^[\x20-\x7e]+$/.test(done), "label and done must be plain letters");
  check(done.length <= 14, `"${done}" is longer than 14 letters`);
  check([...days, shade].every((c) => /^#[0-9A-Fa-f]{6}$/.test(c)), "colors are written #RRGGBB");
  check(existsSync(new URL(`../src/animations/${id}.anim`, import.meta.url)), "no scene yet: draw it in art/scenes.py and run `npm run art`");
}
if (problems.length) {
  console.error(problems.join("\n"));
  process.exit(1);
}
const settings = JSON.parse(readFileSync(file, "utf8"));
settings.fields.theme.options = THEMES.map(({ id, label }) => ({ value: id, label }));
writeFileSync(file, JSON.stringify(settings, null, 2) + "\n");
