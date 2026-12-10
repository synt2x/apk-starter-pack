# APK Starter Pack

[![Лицензия: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Навыки](https://img.shields.io/badge/skills-13-blue.svg)](#-что-внутри)
[![Агенты](https://img.shields.io/badge/agents-OpenCode%20%7C%20Claude%20Code-8A2BE2.svg)](#-установка)
[![Android](https://img.shields.io/badge/Android-Kotlin%20%2B%20Compose-3DDC84.svg?logo=android&logoColor=white)](#-как-это-работает)

[English](README.md) · **Русский**

> 🤖 Самодостаточный навык, который собирает Android-приложение на Kotlin и Compose —
> и не останавливается, пока приложение **не запущено в эмуляторе**. Код, визуал,
> моушн, жесты и мобильные детали собраны в одном `SKILL.md`, без зависимости от
> соседних навыков. Остальной пак остаётся дополнительными справочниками.

## 📦 Что внутри

| Навык | Роль |
|---|---|
| `apk-starter` | Самодостаточный Android/Compose-навык: порядок работ, визуальное направление, взаимодействия, движение, жесты, производительность и обязательный показ в эмуляторе. |
| `ub-mode` | Дисциплина кода: работает → правильно → по практике. |
| `frontend-design` | Визуальное направление, типографика, отказ от шаблонных дефолтов. |
| `ui-ux-pro-max` | Стили, палитры, шрифтовые пары, паттерны компонентов. |
| `apple-design` | Пружины, инерция, прерываемые переходы, материалы, оптика. |
| `emil-design-eng` | Полировка взаимодействий: press/hover, поповеры, тултипы, переходы. |
| `animate` | Решение и сборка анимации: нужно ли, зачем, кривая, длительность, выход. |
| `gestures` | Drag, swipe, шторки, dismiss, pull-to-refresh. |
| `choreograph` | Согласованное движение нескольких элементов и смена экранов. |
| `improve-animations` | Аудит существующего движения и приоритетный план. |
| `animation-performance` | Бюджет кадра, отсутствие джанка, выбор свойств. |
| `mobile-native` | Tap targets, safe area, клавиатура, скролл, поведение на реальном экране. |
| `pick-ui-library` | Чем закрывать drawer, sheet и другие сложные паттерны. |

## 🚀 Установка

Нужен Node.js **22.20+**, больше ничего.

```bash
npx skills add synt2x/apk-starter-pack -g -a opencode
```

Для Claude Code:

```bash
npx skills add synt2x/apk-starter-pack -g -a claude-code
```

Сразу для обоих:

```bash
npx skills add synt2x/apk-starter-pack -g -a opencode claude-code
```

Без `-g` навыки ставятся в текущий проект, а не глобально.

### 🔌 Плагин Claude Code

```bash
/plugin marketplace add synt2x/apk-starter-pack
/plugin install apk-starter-pack@apk-starter-pack
```

## 🧭 Как это работает

1. **Понять задачу** — экраны, данные, что считается готовым. Спросить, а не выдумывать.
2. **Код** — через `ub-mode`: сначала рабочее решение, потом структура.
3. **Каркас** — минимально работающее приложение: вход, навигация, экраны, состояние.
4. **Визуальное направление** — `frontend-design` → `ui-ux-pro-max` → `apple-design`.
5. **Полировка взаимодействий** — `emil-design-eng`.
6. **Движение** — `animate` → `gestures` → `choreograph` → `animation-performance`.
7. **Мобильные детали** — `mobile-native`.

Если в приложении уже есть анимации — сначала `improve-animations` проводит их аудит.

## 🎬 Видимый результат

Навык запрещает собирать «в стол». Работа заканчивается так:

```bash
./gradlew installDebug
adb shell am start -n <app_id>/.MainActivity
adb shell screencap -p /sdcard/screen.png && adb pull /sdcard/screen.png screen.png
```

Скриншот из эмулятора на переднем плане лучше, чем отчёт `BUILD SUCCESSFUL`.

## 🔁 Обновление

```bash
npx skills add synt2x/apk-starter-pack -g
```

Команда обновит навыки, уже установленные из этого пака.

## 🇷🇺 Русские версии

Все навыки, кроме `apk-starter` (он изначально на русском), лежат с русским
переводом рядом с английским оригиналом: `SKILL.ru.md` (и `RECIPES.ru.md`,
`AUDIT.ru.md`, `PLAN-TEMPLATE.ru.md`, где они есть). Английский остаётся
основным — именно его агент читает по умолчанию.

Чтобы агент работал по русскому тексту, замени файл в установленной папке навыка:

```bash
# пример для глобальной установки
cd ~/.agents/skills/apk-starter
mv SKILL.ru.md SKILL.md
```

Следующий `npx skills add …` вернёт английский оригинал — повтори замену, если
снова нужен русский.

## 📄 Лицензии

`apk-starter` и `ub-mode` — MIT, см. [LICENSE](LICENSE).
Сторонние навыки — MIT и Apache-2.0, см.
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) и папку [licenses](licenses).
