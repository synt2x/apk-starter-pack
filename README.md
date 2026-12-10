# APK Starter Pack

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-13-blue.svg)](#-whats-inside)
[![Agents](https://img.shields.io/badge/agents-OpenCode%20%7C%20Claude%20Code-8A2BE2.svg)](#-install)
[![Android](https://img.shields.io/badge/Android-Kotlin%20%2B%20Compose-3DDC84.svg?logo=android&logoColor=white)](#-how-it-works)

**English** · [Русский](README.ru.md)

> 🤖 A self-contained skill that builds Android apps on Kotlin and Compose — and doesn't
> stop until the app is **running in the emulator**. Design, interaction, motion, gestures
> and mobile details live in one `SKILL.md`, so it no longer depends on companion skills.
> The rest of the pack remains as optional deep-dive references.

## 📦 What's inside

| Skill | Role |
|---|---|
| `apk-starter` | Self-contained Android/Compose skill: workflow, visual direction, interaction, motion, gestures, performance and the mandatory emulator demo. |
| `ub-mode` | Code discipline: make it work → make it right → follow practice. |
| `frontend-design` | Visual direction, typography, escaping templated defaults. |
| `ui-ux-pro-max` | Styles, palettes, font pairings, component patterns. |
| `apple-design` | Springs, momentum, interruptible transitions, materials, optics. |
| `emil-design-eng` | Interaction polish: press/hover, popover origin, tooltip timing, transitions. |
| `animate` | Decide and build motion: whether, why, curve, duration, exit. |
| `gestures` | Drag, swipe, sheets, dismiss, pull-to-refresh. |
| `choreograph` | Coordinated motion of several elements and screen changes. |
| `improve-animations` | Audit existing motion, produce a prioritized plan. |
| `animation-performance` | Frame budget, no jank, which properties to animate. |
| `mobile-native` | Tap targets, safe area, keyboard, scroll, real-device behavior. |
| `pick-ui-library` | Which library to use for drawers, sheets and other hard patterns. |

## 🚀 Install

Node.js **22.20+**, nothing else.

```bash
npx skills add synt2x/apk-starter-pack -g -a opencode
```

For Claude Code:

```bash
npx skills add synt2x/apk-starter-pack -g -a claude-code
```

Both at once:

```bash
npx skills add synt2x/apk-starter-pack -g -a opencode claude-code
```

Drop `-g` to install into the current project instead of globally.

### 🔌 Claude Code plugin

```bash
/plugin marketplace add synt2x/apk-starter-pack
/plugin install apk-starter-pack@apk-starter-pack
```

## 🧭 How it works

1. **Understand the task** — screens, data, definition of done. Ask, don't invent.
2. **Code** — through `ub-mode`: working solution first, structure later.
3. **Scaffold** — minimal runnable app: entry, navigation, screens, state.
4. **Visual direction** — `frontend-design` → `ui-ux-pro-max` → `apple-design`.
5. **Interaction polish** — `emil-design-eng`.
6. **Motion** — `animate` → `gestures` → `choreograph` → `animation-performance`.
7. **Mobile details** — `mobile-native`.

If the app already has animations, `improve-animations` audits them first.

## 🎬 The visible result

The skill forbids "build in the dark". The flow ends with:

```bash
./gradlew installDebug
adb shell am start -n <app_id>/.MainActivity
adb shell screencap -p /sdcard/screen.png && adb pull /sdcard/screen.png screen.png
```

A screenshot from a foreground emulator beats `BUILD SUCCESSFUL` every time.

## 🔁 Updating

```bash
npx skills add synt2x/apk-starter-pack -g
```

The command updates the skills already installed from this pack.

## 🇷🇺 Russian versions

All skills except `apk-starter` (authored in Russian) ship with a Russian
translation next to the English original: `SKILL.ru.md` (and `RECIPES.ru.md`,
`AUDIT.ru.md`, `PLAN-TEMPLATE.ru.md` where they exist). English stays canonical —
that is what an agent reads by default.

To make an agent work from the Russian text, replace the file in the installed
skill folder:

```bash
# example for a global install
cd ~/.agents/skills/apk-starter
mv SKILL.ru.md SKILL.md
```

A later `npx skills add …` will restore the English original; repeat the swap if
you want Russian again. See [TRANSLATING.md](TRANSLATING.md) for how the
translations are kept in sync.

## 📄 License

`apk-starter` and `ub-mode` are MIT — see [LICENSE](LICENSE).
Bundled third-party skills are MIT and Apache-2.0 — see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [licenses](licenses).
