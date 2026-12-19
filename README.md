# DesheeLabs Aurora

Aurora is a free, MIT-licensed dark and light appearance theme for Obsidian. It uses cool teal-neutral surfaces, an emerald accent, violet headings, and soft blue links, with a focus on readable development notes and Markdown documents.

## Highlights

- Aurora Night and Aurora Day palettes that follow the app's selected base color scheme.
- Coordinated note backgrounds, typography, code syntax, tables, links, tags, callouts, file navigation, tabs, and graph colors.
- Theme variables for native/mobile compatibility, with restrained mobile typography and reduced-motion styling.
- No remote fonts, external assets, or network requests.

## Install and test

1. Locate a test vault's configuration folder (normally `.obsidian`).
2. Create `.obsidian/themes/DesheeLabs Aurora/`.
3. Place `manifest.json` and `theme.css` in that directory.
4. Open Obsidian, then Settings → Appearance → Themes → choose DesheeLabs Aurora.
5. Switch the Base color scheme between Dark and Light. Open the sample note in `preview/sample-note.md` to check headings, code, tags, links, callouts and tables.
6. Test editor source/live preview, reading view, settings, tabs/sidebar, graph and mobile; keep the default theme available so you can switch back.

The manifest declares minimum app version 1.7.7. It uses public CSS variables and scoped selectors; actual minimum-version, mobile and third-party plugin compatibility must be validated in the application.

## Browser preview

Open `preview.html` locally in a browser and switch Night/Day with the buttons. This sample embeds the same CSS and demonstrates its colors and Markdown styles. It is **not** an installed Obsidian screenshot or a claim of verified Obsidian runtime compatibility. To publish in the theme directory, capture an actual screenshot after installing the theme.

## Project structure

- `theme.css`: the complete installable theme.
- `manifest.json`: theme metadata.
- `versions.json`: compatibility map.
- `preview.html`: standalone browser preview.
- `preview/`: example Markdown note and browser preview template.
- `tests/check-theme.py`: static schema and representative contrast checks.

## License

MIT License. Copyright (c) 2026 Raviranjan Kumar (DesheeLabs); see [LICENSE](LICENSE).
