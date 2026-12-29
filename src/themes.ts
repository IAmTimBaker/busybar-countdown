/**
 * The themes, in the order the settings page lists them. To add one: draw its scene in art/scenes.py under the same
 * id, add it here, then run `npm run art` and `npm run build`. See README.md.
 *
 * - days: the days' color, from the top of the digits to the bottom (#RRGGBB).
 * - shade: the shadow behind words and digits, a very dark tone of the scene.
 * - done: what the bar says over the fireworks once the time comes, 14 letters at most.
 */
export type Theme = {
  readonly id: string;
  readonly label: string;
  readonly days: readonly [string, string];
  readonly shade: string;
  readonly done: string;
};

export const THEMES: readonly Theme[] = [
  { id: "vacation", label: "Vacation", days: ["#FFF080", "#FFA020"], shade: "#1C0830", done: "Bon voyage!" },
  { id: "birthday", label: "Birthday", days: ["#FFF0A0", "#FF90D0"], shade: "#1C0838", done: "Happy birthday" },
  { id: "work_trip", label: "Work Trip", days: ["#FFFFFF", "#FFB060"], shade: "#04142C", done: "Safe travels!" },
  { id: "album", label: "Album Release Date", days: ["#FFE0F4", "#FF70C0"], shade: "#14042C", done: "Out now!" },
  { id: "film", label: "Film Release Date", days: ["#FFF4B0", "#FFB020"], shade: "#200008", done: "Out now!" },
  { id: "concert", label: "Concert or Show", days: ["#FFE8A0", "#FF70C8"], shade: "#0C0418", done: "Showtime!" },
  { id: "wedding", label: "Wedding or Anniversary", days: ["#FFF8D0", "#FFC860"], shade: "#280818", done: "Congrats!" },
  { id: "holiday", label: "Holiday", days: ["#FFF0A0", "#FFC030"], shade: "#040C24", done: "Happy holidays" },
  { id: "game_day", label: "Game Day", days: ["#FFF8B0", "#FFC828"], shade: "#03140C", done: "Game on!" },
  { id: "new_baby", label: "New Baby", days: ["#FFF0F8", "#FFA8D0"], shade: "#141430", done: "Hello, baby!" },
  { id: "graduation", label: "Graduation", days: ["#FFF4B0", "#FFC030"], shade: "#060C2C", done: "You did it!" },
  { id: "moving_day", label: "Moving Day", days: ["#FFF0C0", "#FFA850"], shade: "#08141C", done: "Welcome home!" },
  { id: "retirement", label: "Retirement", days: ["#FFF4C0", "#FFC060"], shade: "#08181C", done: "You're free!" },
  { id: "race_day", label: "Race Day", days: ["#FFFFC0", "#FFC040"], shade: "#1C0410", done: "Go, go, go!" },
  { id: "video_game", label: "Video Game Release", days: ["#C0FFFF", "#40D0FF"], shade: "#0C0420", done: "Press start!" },
  { id: "product_launch", label: "Product Launch", days: ["#FFF0B0", "#FF9840"], shade: "#06082C", done: "We're live!" },
  { id: "deadline", label: "Deadline", days: ["#FFF8A0", "#FFC020"], shade: "#1C0408", done: "Time's up!" },
  { id: "last_school_day", label: "Last Day of School", days: ["#FFF8B0", "#FFD028"], shade: "#06141C", done: "School's out!" },
  { id: "custom", label: "Custom", days: ["#FFF8B0", "#FFD030"], shade: "#0C0828", done: "Happening now!" },
];
