# APK Starter Pack

[![Лицензия: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Навыки](https://img.shields.io/badge/skills-1-blue.svg)](#-что-внутри)
[![Агенты](https://img.shields.io/badge/agents-OpenCode%20%7C%20Claude%20Code-8A2BE2.svg)](#-установка)
[![Android](https://img.shields.io/badge/Android-Kotlin%20%2B%20Compose-3DDC84.svg?logo=android&logoColor=white)](#-как-это-работает)

[English](README.md) · **Русский**

> 🤖 Один самодостаточный навык, который собирает Android-приложение на Kotlin и Compose —
> и не останавливается, пока приложение **не запущено в эмуляторе**. Код, визуал,
> моушн, жесты и мобильные детали собраны в одном `SKILL.md`, без зависимости от
> соседних навыков.

## 📦 Что внутри

| Навык | Роль |
|---|---|
| `apk-starter` | Самодостаточный Android/Compose-навык: порядок работ, визуальное направление, взаимодействия, движение, жесты, производительность и обязательный показ в эмуляторе. |

Соседние навыки, которые раньше лежали в паке, объединены в `apk-starter`.
Если ты устанавливал их раньше — локально они продолжают работать; в репозитории
их больше нет.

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

Без `-g` навык ставится в текущий проект, а не глобально.

### 🔌 Плагин Claude Code

```bash
/plugin marketplace add synt2x/apk-starter-pack
/plugin install apk-starter-pack@apk-starter-pack
```

## 🧭 Как это работает

1. **Рабочий цикл** — сначала работает, потом правильно, потом практика. Один проверяемый шаг за раз.
2. **Визуальное направление** — дизайн от предмета, типографика, цветовые токены, анти-шаблонные правила.
3. **Взаимодействие** — отклик на нажатие, origin поповеров, тултипы, прерываемость.
4. **Гейт движения** — частота, цель, свойства, кривые, длительности, пружины.
5. **Хореография** — роли, один вход на контейнер, stagger, выходы.
6. **Жесты** — tracking 1:1, передача скорости, проекция импульса, rubber-band.
7. **Производительность** — бюджет кадра, только transform/alpha, без рекомпозиции на каждый кадр.
8. **Android/Compose** — таблица перевода в API и небольшие сниппеты.
9. **Эмулятор** — сборка, установка, проверка foreground-активности, скриншот.

Всё лежит в `skills/apk-starter/SKILL.md`.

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

Команда обновит навык, уже установленный из этого пака.

## 📄 Лицензии

`apk-starter` — MIT, см. [LICENSE](LICENSE).
Его правила опираются на навыки о дизайне и движении под MIT и Apache-2.0;
атрибуция сохранена в [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) и папке [licenses](licenses).
