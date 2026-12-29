/** The countdown's own digits. All are 4 wide, so that the line does not jitter as the seconds change. */
const HEIGHT = 7;
const GLYPHS: Record<string, readonly string[]> = {
  "0": [".##.", "#..#", "#..#", "#..#", "#..#", "#..#", ".##."],
  "1": ["..#.", ".##.", "..#.", "..#.", "..#.", "..#.", ".###"],
  "2": [".##.", "#..#", "...#", "..#.", ".#..", "#...", "####"],
  "3": ["###.", "...#", "...#", ".##.", "...#", "...#", "###."],
  "4": ["#..#", "#..#", "#..#", "####", "...#", "...#", "...#"],
  "5": ["####", "#...", "#...", "###.", "...#", "...#", "###."],
  "6": [".##.", "#...", "#...", "###.", "#..#", "#..#", ".##."],
  "7": ["####", "...#", "...#", "..#.", "..#.", ".#..", ".#.."],
  "8": [".##.", "#..#", "#..#", ".##.", "#..#", "#..#", ".##."],
  "9": [".##.", "#..#", "#..#", ".###", "...#", "...#", ".##."],
  d: ["...#", "...#", ".###", "#..#", "#..#", "#..#", ".###"],
  ":": [".", ".", "#", ".", "#", ".", "."],
};

const BLANK = ".";
const SHADE = "z";

function mix(from: string, to: string, t: number): string {
  let out = "#";
  for (let i = 1; i < 7; i += 2) {
    const a = parseInt(from.slice(i, i + 2), 16);
    const b = parseInt(to.slice(i, i + 2), 16);
    out += ((1 << 8) | Math.round(a + (b - a) * t)).toString(16).slice(1);
  }
  return out;
}

export type Part = { readonly text: string; readonly colors: readonly [string, string] };

/** A picture of the parts in a row, each shaded from its first color to its second, with a drop shadow. */
export function drawDigits(parts: readonly Part[], shade: string): string {
  const rows: string[] = [];
  const colors = [`${SHADE} c ${shade}`];
  for (let y = 0; y < HEIGHT; y++) {
    let row = "";
    parts.forEach((part, index) => {
      if (index) row += "..";
      const key = String.fromCharCode((index ? 65 : 97) + y);
      colors.push(`${key} c ${mix(part.colors[0], part.colors[1], y / (HEIGHT - 1))}`);
      for (let i = 0; i < part.text.length; i++) {
        if (i) row += BLANK;
        row += GLYPHS[part.text[i]!]![y]!.replace(/#/g, key);
      }
    });
    rows.push(row + BLANK);
  }
  rows.push(rows[0]!.replace(/./g, BLANK));
  const shaded = rows.map((row, y) => {
    let out = "";
    for (let x = 0; x < row.length; x++) {
      const lit = y > 0 && x > 0 && rows[y - 1]![x - 1] !== BLANK;
      out += row[x] === BLANK && lit ? SHADE : row[x];
    }
    return out;
  });
  return ["! XPM2", `${shaded[0]!.length} ${HEIGHT + 1} ${colors.length + 1} 1`, `${BLANK} c none`, ...colors, ...shaded].join("\n");
}
