# apk-starter-pack

Набор навыков (skills) для AI-агентов: каркас Android-приложения на Kotlin/Compose
с рекламой РСЯ, согласием и политикой — плюс смежные навыки про UI, моушн,
жесты и мобильные детали, на которые каркас ссылается.

## Что внутри

| Навык | Что делает |
|---|---|
| `apk-starter` | Собирает Android-приложение на проверенном каркасе: Kotlin 2.0.21, Compose, Material 3, Room, DataStore, Yandex Mobile Ads 8.7.0, баннер РСЯ, согласие, политика, «Оценить в RuStore», онбординг, настройки. |
| `ub-mode` | Принципы написания кода: сначала работает, потом правильно, потом практики. |
| `ui-ux-pro-max` | Палитры, шрифтовые пары, стили, паттерны компонентов, UX-правила. |
| `apple-design` | Нативный «яблочный» интерфейс: пружины, инерция, материалы, типографика. |
| `gestures` | Drag, swipe, шторки, swipe-to-dismiss, pull-to-refresh. |
| `choreograph` | Согласованное движение нескольких элементов: stagger, hero-вход, смена экрана. |
| `animation-performance` | Анимации в бюджете кадра, без джанка. |
| `mobile-native` | Мобильные детали: tap targets, safe area, 100vh, клавиатура, скролл. |
| `pick-ui-library` | Чем закрывать drawer/sheet и другие сложные UI-паттерны. |

## Установка

Нужен Node.js 22.20+.

```bash
npx skills add <owner>/apk-starter-pack -g -a opencode
```

Для Claude Code:

```bash
npx skills add <owner>/apk-starter-pack -g -a claude-code
```

Или сразу для нескольких агентов:

```bash
npx skills add <owner>/apk-starter-pack -g -a opencode claude-code
```

Без `-g` навыки ставятся в текущий проект, а не глобально.

### Claude Code: как плагин

```bash
/plugin marketplace add <owner>/apk-starter-pack
/plugin install apk-starter-pack@apk-starter-pack
```

## Как пользоваться

После установки достаточно попросить агента собрать Android-приложение —
`apk-starter` подхватится сам. Смежные навыки он подключает по мере
необходимости (визуал, движение, жесты, мобильные детали).

## Лицензии

Код и тексты `apk-starter` и `ub-mode` — MIT, см. [LICENSE](LICENSE).
Сторонние навыки включены на условиях MIT, см.
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) и папку [licenses](licenses).
