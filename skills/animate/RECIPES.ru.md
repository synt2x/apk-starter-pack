# Рецепты анимаций

Готовые к сборке реализации для случаев, которые встречаются чаще всего. Начинай с рецепта, затем адаптируй — не пересобирай с нуля.

Кривые — это токены `--ease-out`, `--ease-in-out` и `--ease-drawer`, определённые в SKILL.md.

---

## Press кнопки

Любой нажимаемый элемент. Мгновенная обратная связь, что интерфейс услышал пользователя.

```css
.button {
  transition: transform 160ms var(--ease-out);
}

.button:active {
  transform: scale(0.97);
}
```

`scale()` масштабирует и дочерние элементы — подпись и иконки идут вместе, что и заставляет это читаться как физический press.

Здесь не нужен hover-гейтинг: `:active` — это настоящий press на touch. Гейти отдельно любой стиль `:hover`.

---

## Dropdown, popover, menu, select

Масштабируется из своего триггера, а не из воздуха.

```css
.popover {
  transform-origin: var(--transform-origin); /* Base UI предоставляет это */
  transition:
    opacity 200ms var(--ease-out),
    transform 200ms var(--ease-out);
}

.popover[data-starting-style],
.popover[data-ending-style] {
  opacity: 0;
  transform: scale(0.95);
}
```

`transform-origin` — это весь смысл: панель должна выглядеть так, будто она вышла из того, по чему ты кликнул.

---

## Tooltip

Та же форма, что у popover, быстрее, плюс деталь, которую упускает большинство реализаций.

```css
.tooltip {
  transform-origin: var(--transform-origin);
  transition:
    transform 125ms var(--ease-out),
    opacity 125ms var(--ease-out);
}

.tooltip[data-starting-style],
.tooltip[data-ending-style] {
  opacity: 0;
  transform: scale(0.97);
}

/* Как только один tooltip открыт, соседние открываются мгновенно */
.tooltip[data-instant] {
  transition-duration: 0ms;
}
```

Начальная задержка предотвращает случайную активацию. После этого пропуск и задержки, и анимации заставляет всю панель инструментов ощущаться быстрее.

---

## Модалка

Единственный popover, который остаётся центрированным.

```css
.modal {
  transform-origin: center; /* исключение — не привязан к триггеру */
  transition:
    opacity 250ms var(--ease-out),
    transform 250ms var(--ease-out);
}

.modal[data-starting-style],
.modal[data-ending-style] {
  opacity: 0;
  transform: scale(0.96);
}

.backdrop {
  transition: opacity 250ms var(--ease-out);
}
```

Анимируй opacity backdrop'а вместе с ним, чтобы они читались как одна поверхность.

---

## Drawer / sheet

```css
.drawer {
  transform: translateY(0);
  transition: transform 500ms var(--ease-drawer);
}

.drawer[data-closed] {
  transform: translateY(100%);
}
```

Именно так Vaul скрывает drawer перед анимацией входа.

Добавь drag — и это становится жестовой задачей — см. **Drag to dismiss** ниже.

---

## Toast

```css
.toast {
  opacity: 1;
  transform: translateY(0);
  transition:
    opacity 400ms ease,
    transform 400ms ease;

  @starting-style {
    opacity: 0;
    transform: translateY(100%);
  }
}
```

- `ease`, а не `ease-out`, чуть медленнее типичного UI: Sonner читается элегантным отчасти потому, что его движение настроено под характер компонента, а не под общий UI-бюджет.
- Если `@starting-style` недоступен, откатывайся к флагу mount:

```jsx
useEffect(() => { setMounted(true); }, []);
// <div data-mounted={mounted}>
```

Когда toasts укладываются и список перестраивается, изменение opacity должно работать против изменения height. Для этой пары нет формулы — настраивай, пока не ощущается правильно, затем проверь снова на следующий день.

---

## Аккордеон / collapse

```css
.content {
  overflow: hidden;
  transition:
    height 200ms var(--ease-out),
    opacity 200ms var(--ease-out);
}
```

Держи коротким — это одна из немногих анимаций, которая стоит layout на каждом кадре, поэтому длинная длительность дорога так же, как и вялая. Измеряй высоту содержимого в JS (или используй headless-примитив, который её предоставляет), а не анимируй к `auto`.

---

## Stagger группового входа

Для списка или сетки, которые пользователь видит изредка — не для списка, мимо которого он прокручивает весь день. Для групповых входов следуй `../choreograph/SKILL.md` (один вход на контейнер, неравномерные задержки).

```css
.item {
  opacity: 0;
  transform: translateY(8px);
  animation: fadeIn 300ms var(--ease-out) forwards;
}

.item:nth-child(2) { animation-delay: 50ms; }
.item:nth-child(3) { animation-delay: 90ms; }
.item:nth-child(4) { animation-delay: 120ms; }

@keyframes fadeIn {
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
```

Stagger декоративен — он никогда не должен блокировать взаимодействие, пока играет.

---

## Hold to confirm

Для деструктивных действий, где обычный клик слишком легко запустить случайно.

```css
.overlay {
  clip-path: inset(0 100% 0 0);
  transition: clip-path 200ms var(--ease-out); /* release: быстро */
}

.button:active .overlay {
  clip-path: inset(0 0 0 0);
  transition: clip-path 2s linear;             /* press: медленно и осознанно */
}

.button:active {
  transform: scale(0.97);
}
```

`linear` здесь правилен — заливка это индикатор прогресса, а прогресс не должен иметь easing.

---

## Индикатор таба с цветовым переходом

Тайминг отдельных цветовых переходов по списку табов никогда не попадает точно. Обрезай вместо этого.

Дублируй список табов. Стилизуй копию как активное состояние — другой фон, другой цвет текста. Обрежь копию так, чтобы показывался только активный таб, и анимируй клип при смене:

```css
.tabs-active-copy {
  clip-path: inset(0 60% 0 20%); /* управляется позицией активного таба */
  transition: clip-path 250ms var(--ease-in-out);
}
```

Текст и фон меняются вместе, в идеальной синхронизации, потому что это один элемент, раскрывающийся, а не два цвета, интерполирующихся друг в друга.

---

## Scroll reveal

Только для маркетинговых поверхностей. Не делай это с функциональным UI, который пользователь посещает ежедневно.

```css
.reveal {
  clip-path: inset(0 0 100% 0);
  transition: clip-path 600ms var(--ease-in-out);
}

.reveal[data-visible] {
  clip-path: inset(0 0 0 0);
}
```

Триггерь через `IntersectionObserver` или `useInView` из Motion с `{ once: true, margin: "-100px" }`. Запускай один раз — повторная анимация при каждой прокрутке мимо — это интерфейс, воюющий со своим читателем.

---

## Drag to dismiss

Жестовый рецепт. Spring'и, а не длительности, потому что пользователь может развернуть движение посреди него.

```js
// Dismiss на флике, а не только на расстоянии
const timeTaken = Date.now() - dragStartTime.current;
const velocity = Math.abs(swipeAmount) / timeTaken;

if (Math.abs(swipeAmount) >= SWIPE_THRESHOLD || velocity > 0.11) {
  dismiss();
}
```

```js
// Устанавливай transform напрямую на перетаскиваемом элементе.
// Управление через CSS-переменную на родителе пересчитывает стили для каждого дочернего элемента.
element.style.transform = `translateY(${distance}px)`;
```

Четыре детали, отличающие хороший drag от плохого:

- **Pointer capture** после начала drag, чтобы он продолжался, когда указатель покидает границы элемента.
- **Защита от мультитача** — `if (isDragging) return` на новых точках касания, иначе переключение пальцев посреди drag заставляет элемент прыгать.
- **Демпфирование за границами** — перетаскивание за естественный край двигает элемент тем меньше, чем дальше он идёт. Реальные вещи замедляются перед остановкой.
- **Трение, а не стена** — разрешай over-drag с возрастающим сопротивлением, а не отказывай в нём.

Успокаивай spring'ом, чтобы прерванный drag сохранял свою скорость:

```js
{ type: "spring", duration: 0.5, bounce: 0.2 }
```

---

## Маскировка crossfade, который не успокаивается

Когда два состояния видимо накладываются во время перехода и никакая настройка easing или длительности не исправляет это, размывай шов:

```css
.content {
  transition:
    filter 200ms ease,
    opacity 200ms ease;
}

.content.transitioning {
  filter: blur(2px);
  opacity: 0.7;
}
```

Без blur глаз читает два отдельных объекта, меняющихся местами. Blur смешивает их в одно воспринимаемое преобразование. Держи ниже 20px — тяжёлый blur дорог, особенно в Safari.

---

## Программно, без библиотеки

Когда движению нужен JS-контроль, но не зависимость, WAAPI даёт тебе производительность уровня CSS:

```js
element.animate(
  [{ clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0 0)' }],
  { duration: 1000, fill: 'forwards', easing: 'cubic-bezier(0.77, 0, 0.175, 1)' }
);
```

Аппаратное ускорение, прерываемость, без стоимости бандла.
