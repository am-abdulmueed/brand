<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://am-abdulmueed.github.io/Brand/v1/banners/pluginstream-dark.svg">
  <img alt="PluginStream. Open-source, plugin-based streaming for every Android screen." src="https://am-abdulmueed.github.io/Brand/v1/banners/pluginstream-light.svg" width="100%">
</picture>

# PluginStream brand assets

Badges, banners and launcher icon previews for [PluginStream](https://pluginstream.pages.dev), generated from config and served from one place:
**<https://am-abdulmueed.github.io/Brand/v1/>**. Browse them all, with copy-ready snippets, in the gallery at **<https://am-abdulmueed.github.io/Brand/>**.

<p>
<a href="https://github.com/am-abdulmueed/PluginStream/releases/latest"><picture><source media="(prefers-color-scheme: dark)" srcset="https://am-abdulmueed.github.io/Brand/v1/badges/pill/get-github-dark.svg"><img alt="Get it on GitHub" src="https://am-abdulmueed.github.io/Brand/v1/badges/pill/get-github-light.svg" height="60"></picture></a>
<a href="https://pluginstream.pages.dev/phone.html"><picture><source media="(prefers-color-scheme: dark)" srcset="https://am-abdulmueed.github.io/Brand/v1/badges/pill/get-phone-dark.svg"><img alt="Download for Android Phone" src="https://am-abdulmueed.github.io/Brand/v1/badges/pill/get-phone-light.svg" height="60"></picture></a>
<a href="https://pluginstream.pages.dev/tv.html"><picture><source media="(prefers-color-scheme: dark)" srcset="https://am-abdulmueed.github.io/Brand/v1/badges/pill/get-tv-dark.svg"><img alt="Download for Android TV" src="https://am-abdulmueed.github.io/Brand/v1/badges/pill/get-tv-light.svg" height="60"></picture></a>
</p>

| Folder                                 | What                                                       | Size                   |
| -------------------------------------- | ---------------------------------------------------------- | ---------------------- |
| [`v1/badges/pill/`](v1/badges/pill)    | Download and call-to-action buttons                        | 60px high              |
| [`v1/badges/split/`](v1/badges/split)  | Info chips, the shields.io replacement                     | 32px high              |
| [`v1/badges/tile/`](v1/badges/tile)    | Project tiles for the GitHub profile and website           | 152 × 152              |
| [`v1/banners/`](v1/banners)            | README banners, plus social previews (`-social-*.png`)     | 1280 × 420, 1280 × 640 |
| [`v1/icons/`](v1/icons)                | Launcher icon previews, SVG and 512px PNG                  | 108dp canvas           |
| [`v1/stars/`](v1/stars)                | Star history chart, updated daily                          | 960 × 460              |
| [`v1/manifest.json`](v1/manifest.json) | Index of every file: kind, id, theme, size, alt text, link |                        |
| [`originals/`](originals)              | The original 48px launcher icons this kit was built from   | 48 × 48                |

Every badge and banner comes as `<id>-light.svg` and `<id>-dark.svg`, and some also as `<id>-light-animated.svg` / `<id>-dark-animated.svg`.
Text is outlined into paths, so the files look the same everywhere and need no fonts.

## Launcher icons

<img alt="All PluginStream launcher icons at a glance" src="PluginStream-icons-sheet.png" width="100%">

| id                     | Name          | Notes                                               |
| ---------------------- | ------------- | --------------------------------------------------- |
| `ps_main`              | PS Classic    | **Main icon.** White PS monogram on navy.           |
| `neon_play`            | Neon Play     | Double-outline neon play mark on black.             |
| `bolt`                 | Bolt          | Black lightning bolt on white.                      |
| `expressive_scallop`   | Scallop       | Cyan scallop, dark PS.                              |
| `expressive_play`      | Sunny Play    | Cyan sunny shape with a play mark on navy.          |
| `expressive_amoled`    | Night Cookie  | Pure black background, PS cut out of a cyan cookie. |
| `expressive_oval`      | Oval          | White oval on cyan.                                 |
| `expressive_pillshape` | Pill          | Cyan capsule on near-white.                         |
| `expressive_sunset`    | Sunset Clover | Warm orange alternate.                              |

Each one also has a `_nightly` version. Generate the full Android resources (adaptive icon XML, monochrome layer for themed icons, colors and `activity-alias` snippet) with:

```sh
cd tools && sh setup.sh && python3 psicons.py   # writes tools/out/icons/<id>/
```

The PS logo in every icon is the original PluginStream logo, traced to a vector path in `tools/ps_logo.py` (from `originals/ps-foreground-original.webp`). To use a cleaner source (SVG), replace `PS_LOGO_D` in that file with a path centred on 0,0 and 100 units tall.

## The URL contract

**Files under `v1/` never change name, never move and are never deleted.** Their content can change (new numbers, small fixes), but every URL keeps working.
CI fails any change that removes or renames a `v1/` path. A redesign that can't keep that promise goes into `v2/`, next to `v1/`.

## Use the assets

Use `<picture>` with `prefers-color-scheme`, so readers with a dark theme get the dark file. GitHub supports this in READMEs.

**Pill** (60px):

```html
<a href="https://github.com/am-abdulmueed/PluginStream/releases/latest">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://am-abdulmueed.github.io/Brand/v1/badges/pill/get-github-dark.svg">
    <img alt="Get it on GitHub" src="https://am-abdulmueed.github.io/Brand/v1/badges/pill/get-github-light.svg" height="60">
  </picture>
</a>
```

**Info chip** (32px):

```html
<a href="https://github.com/am-abdulmueed/PluginStream/releases/latest">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://am-abdulmueed.github.io/Brand/v1/badges/split/release-dark.svg">
    <img alt="Release" src="https://am-abdulmueed.github.io/Brand/v1/badges/split/release-light.svg" height="32">
  </picture>
</a>
```

**Tile** (152px):

```html
<a href="https://github.com/am-abdulmueed/PluginStream">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://am-abdulmueed.github.io/Brand/v1/badges/tile/tile-android-dark.svg">
    <img alt="PluginStream for Android" src="https://am-abdulmueed.github.io/Brand/v1/badges/tile/tile-android-light.svg" width="152">
  </picture>
</a>
```

**Banner** (full width):

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://am-abdulmueed.github.io/Brand/v1/banners/pluginstream-android-dark.svg">
  <img alt="PluginStream for Android" src="https://am-abdulmueed.github.io/Brand/v1/banners/pluginstream-android-light.svg" width="100%">
</picture>
```

**Star history chart** (full width):

```html
<a href="https://github.com/am-abdulmueed/PluginStream/stargazers">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://am-abdulmueed.github.io/Brand/v1/stars/stars-pluginstream-dark.svg">
    <img alt="Star history of PluginStream" src="https://am-abdulmueed.github.io/Brand/v1/stars/stars-pluginstream-light.svg" width="100%">
  </picture>
</a>
```

**Icon preview** (no light/dark versions):

```html
<img alt="PluginStream launcher icon" src="https://am-abdulmueed.github.io/Brand/v1/icons/ps_main-512.png" width="96" height="96">
```

The animated files rotate the shape slowly and stand still for readers who turn on reduced motion. Use them for one hero badge at most.

`v1/manifest.json` lists every file with its `alt` text and `href`, if you'd rather build the list from data.

## Change something

Everything comes from config. Edit `tools/badges.json`, `tools/banners.json`, `tools/stars.json` or `tools/palette.json`, then regenerate:

```sh
cd tools
sh setup.sh                      # once: pinned npm + pip dependencies and the font
python3 psbadges.py              # badges
python3 psbanners.py             # banners
python3 psicons.py --previews-only   # icon previews
python3 make_manifest.py
python3 check_assets.py --base HEAD
```

CI (`.github/workflows/build.yml`) does the same on every push, then `pages.yml` publishes `v1/` and the gallery to GitHub Pages.
The release and download chips refresh daily from the GitHub releases API of `am-abdulmueed/PluginStream` (`stats.yml`).

## Licensing

- Code in `tools/` and `site/`: [GPL-3.0](LICENSE).
- Generated artwork in `v1/`: [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt).
- Google Sans Flex, the typeface outlined into the artwork: [SIL OFL 1.1](LICENSES/OFL-1.1.txt).

## NOTICE

- This kit is derived from the open-source [Flow-Tube/Brand](https://github.com/Flow-Tube/Brand) badge generator (code GPL-3.0, artwork CC BY-SA 4.0). The generator code is reused and adapted under those licenses; all Flow names, logos and artwork have been replaced.
- GitHub, Telegram and Android names and logos are trademarks of their respective owners. Their use here identifies where to get PluginStream or how to reach the community and does not imply endorsement.
- The third-party logos come from [Simple Icons](https://simpleicons.org), released under CC0 1.0.
- Material Symbols are © Google, licensed under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- The PluginStream name and logo identify the PluginStream project. CC BY-SA 4.0 covers the artwork's copyright only, not trademark rights.
