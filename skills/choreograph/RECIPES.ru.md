# Рецепты хореографии

Готовые к копированию паттерны для отношений из [SKILL.md](SKILL.md). Значения — отправные точки, поэтому настраивайте их по записи.

## Перекрытие: CSS stagger с переменной задержки

Для одноразовых входов (hero, вступление персонального сайта). Каждый элемент несёт свою задержку в custom property, поэтому не нужен отдельный класс на элемент. Промежутки уменьшаются по ходу группы (120ms, затем 80ms), поэтому это читается как волна, а не метроном.

```tsx
<div className="stagger">
  <h1 style={{ "--delay": "0ms" }}>Title</h1>
  <p style={{ "--delay": "0ms" }}>First paragraph, same beat as the title</p>
  <p style={{ "--delay": "120ms" }}>Supporting paragraph</p>
  <div style={{ "--delay": "200ms" }}>CTAs</div>
</div>
```

```css
.stagger > * {
  animation: enter 0.6s ease both;
  animation-delay: var(--delay, 0ms);
}

@keyframes enter {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
}

@media (prefers-reduced-motion: reduce) {
  .stagger > * {
    animation-name: fade;
    animation-delay: 0ms;
  }
  @keyframes fade {
    from { opacity: 0; }
  }
}
```

- `both` обязателен. `backwards` применяет первый keyframe в течение задержки, чтобы поздние элементы не мигали конечным состоянием до анимации. `forwards` удерживает конечное состояние.
- Пропуск `to` заставляет keyframe анимироваться к собственным стилям элемента.
- Изменение custom property на родителе пересчитывает стили для всех потомков. Это нормально для одноразового входа, но не гоняйте покадровые значения (drag) через наследуемую переменную на большом дереве.

## Перекрытие: варианты Motion с неравномерным stagger

```tsx
import { motion, stagger } from "motion/react";

const list = {
  hidden: {},
  show: {
    transition: {
      // Задержки уменьшаются по ходу группы, поэтому это читается как волна, а не метроном
      delayChildren: stagger(0.06, { ease: "easeOut" }),
    },
  },
};

const lead = {
  hidden: { opacity: 0, y: 12 },
  show: { opacity: 1, y: 0, transition: { duration: 0.5, ease: [0.23, 1, 0.32, 1] } },
};

const support = {
  hidden: { opacity: 0, y: 6 },
  show: { opacity: 1, y: 0, transition: { duration: 0.4, ease: [0.23, 1, 0.32, 1] } },
};

const decoration = {
  hidden: { opacity: 0 },
  show: { opacity: 1, transition: { duration: 0.3 } },
};

<motion.section variants={list} initial="hidden" animate="show">
  <motion.span variants={decoration}>New</motion.span>
  <motion.h1 variants={lead}>Title</motion.h1>
  <motion.p variants={support}>Subtitle</motion.p>
  <motion.div variants={support}>CTAs</motion.div>
</motion.section>
```

- Каждая роль получает свой вариант (дистанция, длительность). Stagger задаёт только *когда* каждый из них начинается.
- `stagger(0.05, { from: "center" })` расходится из середины. Используйте числовой индекс, чтобы расходиться от элемента, с которым взаимодействовал пользователь.
- Более старые версии Motion используют `staggerChildren: 0.06` вместо `delayChildren: stagger(...)`.
- Для длинных списков дайте элементам после первых 5 ту же задержку, что и у 5-го, чтобы группа никогда не занимала больше ~300ms.

## Вместе: убрать уходящий элемент из потока

Соседи закрывают промежуток *пока* удалённый элемент угасает, а не после.

```tsx
<ul>
  <AnimatePresence mode="popLayout" initial={false}>
    {chips.map((chip) => (
      <motion.li
        key={chip.id}
        layout
        exit={{ opacity: 0, scale: 0.95 }}
        transition={{ duration: 0.2, ease: [0.23, 1, 0.32, 1] }}
      >
        {chip.label}
      </motion.li>
    ))}
  </AnimatePresence>
</ul>
```

Без библиотеки: перед запуском exit прочитайте offset элемента, задайте ему `position: absolute` с этими `top`/`left` (родителю нужен `position: relative`), затем анимируйте его наружу. Анимируйте соседей через FLIP или дайте им перестроиться.

## Вместе: crossfade view в изменяющемся по размеру контейнере

Высота контейнера и смена контента — один объект: одинаковая длительность, одинаковое семейство easing.

```tsx
import useMeasure from "react-use-measure";

const [ref, bounds] = useMeasure();
const prevHeight = useRef<number>();

// Длительность fade масштабируется с тем, насколько далеко двигается контейнер
const fadeDuration = useMemo(() => {
  const MIN = 0.15;
  const MAX = 0.27;
  if (!prevHeight.current) {
    prevHeight.current = bounds.height;
    return MIN;
  }
  const delta = Math.abs(bounds.height - prevHeight.current);
  prevHeight.current = bounds.height;
  return Math.min(Math.max(delta / 500, MIN), MAX);
}, [bounds.height]);

<motion.div
  animate={{ height: bounds.height }}
  transition={{ duration: 0.27, ease: [0.25, 1, 0.5, 1] }}
  style={{ overflow: "hidden" }}
>
  <div ref={ref}>
    <AnimatePresence initial={false} mode="popLayout">
      <motion.div
        key={view}
        initial={{ opacity: 0, scale: 0.96 }}
        animate={{ opacity: 1, scale: 1 }}
        exit={{ opacity: 0, scale: 0.96 }}
        transition={{ duration: fadeDuration, ease: "easeOut" }}
      >
        {content}
      </motion.div>
    </AnimatePresence>
  </div>
</motion.div>
```

- Высота использует сильный `ease-out`, а контент — более лёгкую кривую из того же семейства, поэтому смена остаётся видимой, не выпадая из синхронизации.
- `key` у ребёнка — это то, что сообщает `AnimatePresence`, что view ушёл. Отсутствующий key — первое, что нужно проверить, когда exit не проигрывается.
- Если контейнер — часть более крупного компонента (drawer), приведите собственную длительность открытия этого компонента в соответствие с этой, чтобы всё ощущалось единой сущностью.

## Шаги с учётом направления

```tsx
const [[step, direction], setStep] = useState([0, 0]);
const go = (d: 1 | -1) => setStep(([s]) => [s + d, d]);

const variants = {
  initial: (d: number) => ({ x: `${110 * d}%`, opacity: 0 }),
  active: { x: "0%", opacity: 1 },
  exit: (d: number) => ({ x: `${-110 * d}%`, opacity: 0 }),
};

<MotionConfig transition={{ type: "spring", duration: 0.5, bounce: 0 }}>
  <AnimatePresence mode="popLayout" initial={false} custom={direction}>
    <motion.div
      key={step}
      custom={direction}
      variants={variants}
      initial="initial"
      animate="active"
      exit="exit"
    >
      {content}
    </motion.div>
  </AnimatePresence>
  <motion.div layout>{/* Back / Continue следуют за изменением высоты */}</motion.div>
</MotionConfig>
```

`custom` ставится **и** на `AnimatePresence`, **и** на ребёнка. Уходящий ребёнок читает последнее направление из `AnimatePresence`. Без этого он использует направление, которое было у него при монтировании.

Для небольших контейнеров или похожих view замените слайд на 110% на crossfade со сдвигом 8px и лёгким blur. Глаза почти не двигаются, а изменение всё равно читается.

## Sequence: одно рисование за другим

```css
.square {
  animation: draw 0.6s cubic-bezier(0.645, 0.045, 0.355, 1) forwards;
}

.checkmark {
  animation: draw 0.4s cubic-bezier(0.645, 0.045, 0.355, 1) forwards;
  animation-delay: 0.5s; /* чуть раньше, чем закончатся 0.6s квадрата */
}

@keyframes draw {
  to { stroke-dashoffset: 0; }
}
```

С `pathLength="100"` на обоих путях `stroke-dasharray: 100; stroke-dashoffset: 100` скрывает каждый из них круглыми числами. Запуск галочки за 0.1s до завершения квадрата делает передачу эстафеты читаемой как один жест.

## Sequence: морф между двумя насыщенными состояниями с crossfade

`mode="wait"` — безопасный вариант по умолчанию, когда контейнер меняет ширину *и* высоту между плотными view. Чтобы всё же сохранить crossfade:

1. Отрисуйте активный view дважды. Копия A анимирует только **вход**. Копия B — `position: absolute`, сидит на `opacity: 0` и становится видимой только при **выходе**: её exit — keyframe, который начинается с `opacity: 1` и угасает.
2. Дайте уходящей копии собственный transform в зависимости от того, куда движется контейнер. Увеличивайте её, если следующее состояние больше, и уменьшайте, если меньше, причём `scaleX` тянет её к центру, когда контейнер сужается, чтобы она не вылезала за края.
3. При горстке состояний задайте эти значения (и bounce пружины) вручную для каждой пары состояний и передавайте их через `custom`. Меньшие состояния получают больше bounce.

## Carry: управление анимацией shared layout через родителя

Вы не можете настроить путь, который проходит анимация `layoutId`, но можете двигать контейнер, в который она приземляется.

```tsx
<motion.div
  animate={{ y: 73 }}
  transition={{ delay: 0.13, duration: 0.3, ease: [0.23, 1, 0.32, 1] }}
>
  {selected.map((img) => (
    <motion.img key={img.id} layoutId={img.id} src={img.src} />
  ))}
</motion.div>
```

Изображения морфят в корзину *и* падают вместе с ней. Покажите переднюю грань корзины с задержкой, рассчитанной на момент, когда изображения почти приземлились, чтобы они никогда заметно не проходили сквозь неё.

## Императивная оркестрация (`useAnimate`)

Используйте это только когда несколько элементов координируются через несколько событий и вам нужно дожидаться завершения.

```tsx
const [scope, animate] = useAnimate();
const running = useRef<ReturnType<typeof animate>[]>([]);

function play(steps: ReturnType<typeof animate>[]) {
  running.current.forEach((a) => a.stop()); // никогда не наслаивайте sequence
  running.current = steps;
  return Promise.all(steps);
}

const onEnter = async () => {
  await play([
    animate("[data-animate='icon']", { y: -4 }, { duration: 0.3 }),
    ...[...scope.current.querySelectorAll("[data-animate='line']")].map((el, i) =>
      animate(
        el,
        { strokeDashoffset: [1.05, 0] },
        { duration: 0.5, times: [0.7, 0.9], delay: i === 1 ? 0 : 0.04 },
      ),
    ),
  ]);
};

const onClick = () => {
  // Повторное действие пропускает разгон: те же пропорции, раньше в таймлайне
  play([animate("[data-animate='bg']", { scale: [1, 0.96, 1.02, 1] }, { duration: 0.4 })]);
};

const onLeave = async () => {
  await play([/* сбросить каждый элемент */]);
  startIdle(); // только после завершения сброса
};

function startIdle() {
  // Отслеживается в `running`, поэтому следующий onEnter останавливает цикл
  running.current = [
    animate("[data-animate='icon']", { y: [0, -3, 0] }, {
      delay: 2.5,
      repeat: Infinity,
      repeatDelay: 6,
    }),
  ];
}
```

- Таргетьте элементы селекторами `data-animate` внутри `scope` вместо хранения ref на каждый элемент.
- Дожидайтесь `Promise.all`, когда длительности различаются. Дожидаться только одной анимации безопасно, лишь когда у всех одинаковая длительность.
