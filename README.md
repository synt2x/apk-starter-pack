# APK Starter Pack

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Skills](https://img.shields.io/badge/skills-1-blue.svg)](#-whats-inside)
[![Agents](https://img.shields.io/badge/agents-OpenCode%20%7C%20Claude%20Code-8A2BE2.svg)](#-install)
[![Android](https://img.shields.io/badge/Android-Kotlin%20%2B%20Compose-3DDC84.svg?logo=android&logoColor=white)](#-how-it-works)

**English** · [Русский](README.ru.md)

> 🤖 One self-contained skill that builds Android apps on Kotlin and Compose — and doesn't
> stop until the app is **running in the emulator**. Design, interaction, motion, gestures
> and mobile details live in one `SKILL.md`, with no dependency on companion skills.

## 📦 What's inside

| Skill | Role |
|---|---|
| `apk-starter` | Self-contained Android/Compose skill: workflow, visual direction, interaction, motion, gestures, performance and the mandatory emulator demo. |

The companion skills that used to live here are merged into `apk-starter`.
If you installed them earlier, they keep working locally; the repo no longer ships them.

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

1. **Workflow** — make it work, then make it right, then follow practice. One runnable step at a time.
2. **Visual direction** — subject-driven design, typography, color tokens, anti-template rules.
3. **Interaction** — press feedback, popover origin, tooltips, interruptibility.
4. **Motion gate** — frequency, purpose, properties, easing, duration, springs.
5. **Choreography** — roles, one entrance per container, stagger, exits.
6. **Gestures** — 1:1 tracking, velocity handoff, momentum projection, rubber-banding.
7. **Performance** — frame budget, transform/alpha only, no per-frame recomposition.
8. **Android/Compose** — API translation table and small snippets.
9. **Emulator** — build, install, foreground check, screenshot.

Everything is in `skills/apk-starter/SKILL.md`.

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

The command updates the skill already installed from this pack.

## 📄 License

`apk-starter` is MIT — see [LICENSE](LICENSE).
Its guidance draws on MIT- and Apache-2.0-licensed design and motion skills;
attribution is kept in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [licenses](licenses).
