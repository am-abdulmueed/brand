<div align="center">

# PluginStream Icon Pack

**20 original launcher icons for [PluginStream](https://pluginstream.pages.dev). Modern, minimal, and free to use.**

<img src="PluginStream-IconPack-sheet.png" alt="All PluginStream icons" width="100%">

</div>

## What is this

A set of alternate app icons for PluginStream (phone and Android TV). Every icon is drawn from flat vector shapes on a 512 × 512 canvas, so it stays sharp at any size and works with Android's round, squircle and themed masks.

Each icon comes in three formats that are generated from the same drawing:

| Folder | Format | Use it for |
| --- | --- | --- |
| [`svg/`](svg) | SVG | Source art, web, design tools |
| [`xml/`](xml) | Android VectorDrawable | Drop into `res/drawable/` |
| [`pack/`](pack) | Kotlin, Compose `ImageVector` | Use directly in Jetpack Compose (package `com.pluginstream.iconpack`) |
| [`previews/`](previews) | PNG, 512px | Previews, store listings |
| [`metadata.json`](metadata.json) | JSON | Index: id, name, author, file |

## Static and animated

Every icon in this repo, the 20 Icon Pack icons and the Brand launcher icons, comes as a static and an animated file. They all live in [`v1/icons/`](v1/icons):

| File | What |
| --- | --- |
| `<id>.svg` | Static SVG |
| `<id>-animated.svg` | Animated SVG, the foreground beats (respects reduced motion) |
| `<id>-512.png` | 512px PNG |

`python3 tools/pack_icons.py` rebuilds the Icon Pack files from `svg/` and `previews/`, then `python3 tools/make_manifest.py` refreshes `v1/manifest.json`. The Brand badges, banners and star charts sit in `v1/` next to the icons.

## Website

`index.html` is a ready-to-host gallery: search, a squircle / circle / square mask switch, a home-screen preview, and one-click downloads and copy buttons for every icon.

- **Local preview:** run `python -m http.server 8000` in this folder, then open <http://localhost:8000/>.
- **GitHub Pages:** Settings, Pages, Deploy from a branch, `main` and `/ (root)`. The file `.nojekyll` is already here.
- **After you add or change icons:** run `python3 tools/build_site.py` to rebuild `index.html`. It reads `metadata.json`, `tools/notes.json` (the one-line description of each icon) and the files in `pack/`.

## Icons

| | Name | File | Notes |
| --- | --- | --- | --- |
| <img src="previews/828389.png" width="64"> | **PS Classic** | `ps_classic_am_abdulmueed_828389` | Main icon. White PS logo on PluginStream navy. |
| <img src="previews/752599.png" width="64"> | **PS Paper** | `ps_paper_am_abdulmueed_752599` | Warm paper background, ink PS logo, one cyan dot. |
| <img src="previews/454866.png" width="64"> | **PS Neon** | `ps_neon_am_abdulmueed_454866` | Glowing cyan ring around a cyan PS logo on black. |
| <img src="previews/518768.png" width="64"> | **PS Amoled** | `ps_amoled_am_abdulmueed_518768` | Pure black with a cyan to indigo gradient PS logo. |
| <img src="previews/353027.png" width="64"> | **PS Brutal** | `ps_brutal_am_abdulmueed_353027` | Bold orange with a white card and a hard offset shadow. |
| <img src="previews/119161.png" width="64"> | **Play Prism** | `play_prism_am_abdulmueed_119161` | Pink to orange gradient, rounded play with a ghost copy. |
| <img src="previews/442952.png" width="64"> | **Play Orbit** | `play_orbit_am_abdulmueed_442952` | Orbit rings around a cyan play button. |
| <img src="previews/810453.png" width="64"> | **Pixel Play** | `pixel_play_am_abdulmueed_810453` | A play button built from pixels. |
| <img src="previews/902333.png" width="64"> | **Bolt Flat** | `bolt_flat_am_abdulmueed_902333` | Black lightning bolt on bright yellow. |
| <img src="previews/165925.png" width="64"> | **Bolt Duo** | `bolt_duo_am_abdulmueed_165925` | Cyan and pink halves of a bolt on black. |
| <img src="previews/607530.png" width="64"> | **Plug Minimal** | `plug_minimal_am_abdulmueed_607530` | A plug on a blue to cyan gradient. Plugin, simplified. |
| <img src="previews/730514.png" width="64"> | **Plug Stream** | `plug_stream_am_abdulmueed_730514` | A plug sending out signal arcs. |
| <img src="previews/386315.png" width="64"> | **Screen Play** | `screen_play_am_abdulmueed_386315` | TV outline with a play button in mint. |
| <img src="previews/271378.png" width="64"> | **Film Reel** | `film_reel_am_abdulmueed_271378` | A film reel with five sprocket holes. |
| <img src="previews/988295.png" width="64"> | **Clapper** | `clapper_am_abdulmueed_988295` | A clapperboard with a play mark cut out. |
| <img src="previews/318364.png" width="64"> | **Cube** | `cube_am_abdulmueed_318364` | A three-tone isometric block. Plugins are blocks. |
| <img src="previews/580086.png" width="64"> | **Puzzle** | `puzzle_am_abdulmueed_580086` | One puzzle piece. Plugins fit together. |
| <img src="previews/852192.png" width="64"> | **Half Play** | `half_play_am_abdulmueed_852192` | Split circle, white and cyan, with a navy play. |
| <img src="previews/456189.png" width="64"> | **Soft Play** | `soft_play_am_abdulmueed_456189` | Quiet tone on tone. Sand and ink. |
| <img src="previews/517185.png" width="64"> | **Play Brutal** | `play_brutal_am_abdulmueed_517185` | Yellow with a bold outlined play and hard shadow. |

## Use an icon

**Jetpack Compose**

```kotlin
Image(imageVector = IconPsClassicByAmAbdulmueed828389, contentDescription = null)
```

**Android launcher (activity-alias)**

Copy the XML from `xml/` into `res/drawable/` and use it as the `android:icon` of an `activity-alias`. For adaptive icons, use the XML as the foreground and set the background colour to match.

## Contributing

1. Fork this repo.
2. Add your SVG as `submissions/<name>.svg` (SVG only, max 700KB).
3. Open a pull request and fill in the metadata block of the PR template.

Only submit original work, or work you are allowed to redistribute under CC BY-SA 4.0. The `build` workflow validates the SVG, stores it in `svg/` and renders a preview. It needs a repository secret called `ICON_PACK_PAT`.

To regenerate everything after you change a design, run the `update` workflow.

## License

Icons: [CC BY-SA 4.0](LICENSE). See [`NOTICE.md`](NOTICE.md) for credits.

Designed by am-abdulmueed
