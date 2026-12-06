# apk-starter-pack

Набор навыков (skills) для AI-агентов: оркестратор `apk-starter`, который собирает
Android-приложение и доводит его до видимого результата в эмуляторе, плюс
профильные навыки, на которые он опирается — код, визуал, моушн, жесты и
мобильные детали.

## Что внутри

| Навык | Что делает |
|---|---|
| `apk-starter` | Оркестратор Android-приложения: порядок работ, общие правила, обязательный запуск в эмуляторе и показ результата. Своих шаблонов не держит — отдаёт области профильным навыкам. |
| `ub-mode` | Дисциплина написания кода: работает → правильно → по практике. |
| `frontend-design` | Визуальное направление, типографика, отказ от шаблонных дефолтов. |
| `ui-ux-pro-max` | Палитры, шрифтовые пары, стили, паттерны компонентов, UX-правила. |
| `apple-design` | Нативный «яблочный» интерфейс: пружины, инерция, материалы, типографика. |
| `emil-design-eng` | Полировка взаимодействий: press/hover, поповеры, тултипы, переходы. |
| `animate` | Решение и сборка анимации: нужно ли, зачем, кривая, длительность, выход. |
| `gestures` | Drag, swipe, шторки, swipe-to-dismiss, pull-to-refresh. |
| `choreograph` | Согласованное движение нескольких элементов: stagger, hero-вход, смена экрана. |
| `improve-animations` | Аудит существующего движения и приоритетный план улучшений. |
| `animation-performance` | Анимации в бюджете кадра, без джанка. |
| `mobile-native` | Мобильные детали: tap targets, safe area, 100vh, клавиатура, скролл. |
| `pick-ui-library` | Чем закрывать drawer/sheet и другие сложные UI-паттерны. |

## Установка

Нужен Node.js 22.20+.

```bash
npx skills add synt2x/apk-starter-pack -g -a opencode
```

Для Claude Code:

```bash
npx skills add synt2x/apk-starter-pack -g -a claude-code
```

Или сразу для нескольких агентов:

```bash
npx skills add synt2x/apk-starter-pack -g -a opencode claude-code
```

Без `-g` навыки ставятся в текущий проект, а не глобально.

### Claude Code: как плагин

```bash
/plugin marketplace add synt2x/apk-starter-pack
/plugin install apk-starter-pack@apk-starter-pack
```

## Как пользоваться

После установки достаточно попросить агента собрать Android-приложение —
`apk-starter` подхватится сам и по ходу работы подключит профильные навыки.
Требование навыка: результат должен быть запущен в эмуляторе на переднем плане
и показан скриншотом, а не отчётом «BUILD SUCCESSFUL».

## Лицензии

`apk-starter` и `ub-mode` — MIT, см. [LICENSE](LICENSE).
Сторонние навыки включены на условиях MIT и Apache-2.0, см.
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) и папку [licenses](licenses).
