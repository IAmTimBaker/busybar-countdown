/** The bar's fonts hold plain ASCII only, so accented letters are drawn without their accents. */
const FOLD: Record<string, string> = {
  A: "ÀÁÂÄÃÅĀĂĄ", AE: "Æ", C: "ÇĆĈĊČ", D: "ÐĎĐ", E: "ÈÉÊËĒĔĖĘĚ", G: "ĜĞĠĢ", H: "ĤĦ", I: "ÌÍÎÏĨĪĬĮİ", J: "Ĵ", K: "Ķ",
  L: "ĹĻĽĿŁ", N: "ÑŃŅŇ", O: "ÒÓÔÖÕØŌŎŐ", OE: "Œ", R: "ŔŖŘ", S: "ŚŜŞŠȘ", T: "ŢŤŦȚ", TH: "Þ", U: "ÙÚÛÜŨŪŬŮŰŲ",
  W: "Ŵ", Y: "ÝŶŸ", Z: "ŹŻŽ", a: "àáâäãåāăą", ae: "æ", c: "çćĉċč", d: "ðďđ", e: "èéêëēĕėęě", g: "ĝğġģ", h: "ĥħ",
  i: "ìíîïĩīĭįı", j: "ĵ", k: "ķ", l: "ĺļľŀł", n: "ñńņň", o: "òóôöõøōŏő", oe: "œ", r: "ŕŗř", s: "śŝşšș", ss: "ß",
  t: "ţťŧț", th: "þ", u: "ùúûüũūŭůűų", w: "ŵ", y: "ýŷÿ", z: "źżž",
  "'": "‘’‚′`´", '"': "“”„″«»", "-": "‐‑‒–—―−", "...": "…", " ": "\u00a0\u2009\u200a\u202f\u3000", x: "×", "*": "•·★",
};

const KEYS = Object.keys(FOLD);

/** `text` in the bar's letters, or "" when nothing readable is left. */
export function toAscii(text: string): string {
  let out = "";
  for (let i = 0; i < text.length; i++) {
    const code = text.charCodeAt(i);
    if (code >= 0x20 && code < 0x7f) out += text[i];
    else if (code > 0x7f) out += KEYS.find((key) => FOLD[key]!.indexOf(text[i]!) >= 0) ?? "";
  }
  out = out.replace(/\(\s*\)|\[\s*\]/g, "").replace(/\s+/g, " ").trim();
  return /[A-Za-z0-9]/.test(out) ? out : "";
}
