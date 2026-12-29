# Countdown for BUSY Bar

Counts down to any event, second by second, with an animated scene to match. When the time comes, fireworks go off over
a message such as "Happy birthday" or "Out now!". They stay until you set the next event.

![Vacation](screenshots/vacation.png)
![Birthday](screenshots/birthday.png)
![Film Release Date](screenshots/film.png)
![The finish](screenshots/finish.png)

- 19 themes: Vacation, Birthday, Work Trip, Album Release Date, Film Release Date, Concert or Show, Wedding or
  Anniversary, Holiday, Game Day, New Baby, Graduation, Moving Day, Retirement, Race Day, Video Game Release, Product
  Launch, Deadline, Last Day of School and Custom
- Moving scenes, or the same pictures held still
- Fireworks and a message of its own for every theme
- The event, its date and the days left on the back display

The app runs on the bar by itself. It needs no account and no computer. The bar must know the right time and time zone.

## Use it

Install Countdown from the BUSY Apps Catalog. Then open the bar's web page (http://10.0.4.20 with the bar on USB), go to
Apps, choose Countdown, set your event and press Start. A later change shows on the bar within 15 seconds.

To open it from the bar, turn the mode selector to Apps. Press Back to leave it; the other buttons do nothing.

## Settings

| Setting | What it does |
|---|---|
| Event name | Shown above the countdown. A long name scrolls. Left empty, it is the theme's name. |
| Theme | The scene, the colors and the message at the end. |
| Style | Animated, or Simple: the same picture held still. The finish is animated in both. |
| Month, Day, Year, Time | When it happens (2026 to 2057), on the clock of the bar's time zone. |

## Good to know

- Daylight saving time is allowed for in the US, Canada, Europe, Australia and New Zealand. In other places that change
  their clocks, a countdown across the change is an hour off until the clocks change.
- The bar's fonts have plain Latin letters only, so accents are dropped (Zoe).
- Past 999 days, the seconds are left out to make room.

## Build it

With Node 24:

```sh
npm install
npx busy-cli build        # makes dist/io.github.iamtimbaker.countdown.tgz
npx busy-cli app install  # with the bar on USB
npx busy-cli app run
```

`npm test` checks the dates and time zones; `npm run typecheck` checks the code.

## Add a theme

1. In `art/scenes.py`, write a function that draws the scene at a moment `t` (0 to 1 over a 4 second loop), and add it
   to `SCENES`. The picture goes in the left 16 columns; `quiet()` dims the rest so the words stand out.
2. Add a line with the same name to `src/themes.ts`: its label, colors and message.
3. Draw and build it, with Python 3 and a copy of https://github.com/busy-app/busybar-firmware for its encoder:

```sh
pip install numpy pillow colorlog
FIRMWARE=<path to busybar-firmware> npm run art -- my_theme
npm run build  # also adds the theme to the settings
```

## License

MIT, see [LICENSE](LICENSE).
