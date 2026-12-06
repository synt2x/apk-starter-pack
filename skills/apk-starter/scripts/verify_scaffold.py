#!/usr/bin/env python3
"""Эвристическая проверка Android-проекта на каркасе manifest_app.

Ищет оставшиеся заглушки, демо-рекламу, лишние баннеры и ручные loadAd.
Это не замена проверке на устройстве: предупреждения нужно смотреть глазами.

Использование:
    python verify_scaffold.py <путь к проекту>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

TEXT_SUFFIXES = {".kt", ".kts", ".xml", ".properties", ".toml", ".md"}
SKIP_DIRS = {"build", ".gradle", ".git", ".idea", "node_modules"}

KNOWN_PLACEHOLDERS = [
    "<app_id>",
    "<Название>",
    "<ID блока РСЯ>",
    "<ссылка на магазин>",
    "<ссылка на RuStore>",
    "<файл-бэкапа>",
    "<e-mail поддержки>",
    "<ссылка донатов>",
    "<объект>",
    "<экран>",
    "<App>",
]
# Тег с кириллицей внутри — почти наверняка незаменённая заглушка,
# а не XML-разметка.
CYRILLIC_TAG = re.compile(r"<[^<>\n]*[А-Яа-яЁё][^<>\n]*>")

errors: list[str] = []
warnings: list[str] = []
notes: list[str] = []


def iter_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in TEXT_SUFFIXES:
            yield path


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="utf-8", errors="replace")


def main() -> int:
    if len(sys.argv) != 2:
        print("Использование: python verify_scaffold.py <путь к проекту>")
        return 2

    root = Path(sys.argv[1]).expanduser().resolve()
    if not root.is_dir():
        print(f"Нет такой папки: {root}")
        return 2

    files = list(iter_files(root))
    if not files:
        print(f"В {root} не найдено исходников Android-проекта.")
        return 2

    kt_files = [p for p in files if p.suffix == ".kt"]
    manifests = [p for p in files if p.name == "AndroidManifest.xml"]
    gradle_files = [p for p in files if p.name in {"build.gradle.kts", "gradle.properties"}]

    banner_calls: list[tuple[Path, int]] = []
    manual_loads: list[tuple[Path, int]] = []
    has_consent = False
    has_initialize = False
    has_rate = False
    has_privacy = False
    banner_visible = False

    for path in files:
        text = read(path)
        rel = path.relative_to(root)
        lines = text.splitlines()

        for placeholder in KNOWN_PLACEHOLDERS:
            if placeholder in text:
                errors.append(f"{rel}: не заменена заглушка {placeholder}")

        for match in CYRILLIC_TAG.finditer(text):
            tag = match.group(0)
            if tag not in KNOWN_PLACEHOLDERS:
                line = text.count("\n", 0, match.start()) + 1
                warnings.append(f"{rel}:{line}: похоже на заглушку {tag}")

        if "demo-banner-yandex" in text:
            notes.append(
                f"{rel}: найден demo-banner-yandex — допустим только в debug; "
                "в release должен быть реальный ID"
            )

        if "setUserConsent" in text:
            has_consent = True
        if "YandexAds.initialize" in text or "YandexAds.initialize(" in text:
            has_initialize = True
        if "openRuStoreListing" in text or "RUSTORE_APP_URL" in text:
            has_rate = True
        if "PrivacyPolicyDialog" in text:
            has_privacy = True

        if path.suffix == ".kt":
            if "fun AdBanner(" in text and "visible: Boolean" in text:
                banner_visible = True

            for number, line in enumerate(lines, 1):
                stripped = line.lstrip()
                if stripped.startswith("//") or stripped.startswith("*"):
                    continue
                if re.search(r"\bAdBanner\s*\(", line) and "fun AdBanner" not in line:
                    banner_calls.append((rel, number))
                if "loadAd(" in line and path.name != "AdBanner.kt" and "ads-kit" not in str(rel):
                    manual_loads.append((rel, number))

    # Манифест: автоинициализация должна быть выключена.
    autoinit_off = False
    for path in manifests:
        text = read(path)
        if "AUTOMATIC_SDK_INITIALIZATION" in text and re.search(
            r'android:name="com\.yandex\.mobile\.ads\.AUTOMATIC_SDK_INITIALIZATION"\s+'
            r'android:value="false"',
            text,
        ):
            autoinit_off = True
    if not autoinit_off:
        errors.append(
            "AndroidManifest.xml: нет отключения автоинициализации "
            "com.yandex.mobile.ads.AUTOMATIC_SDK_INITIALIZATION=false"
        )

    for rel, line in banner_calls:
        notes.append(f"{rel}:{line}: вызов AdBanner() — проверьте, что экземпляр один")
    if len(banner_calls) > 1:
        warnings.append(
            f"Найдено {len(banner_calls)} вызовов AdBanner(). На экране должен быть "
            "один sticky: корневой экземпляр выше NavHost, без баннеров на экранах."
        )

    for rel, line in manual_loads:
        warnings.append(
            f"{rel}:{line}: ручной loadAd() вне AdBanner — не вызывайте его "
            "при навигации и не ретрайте сразу после ошибки"
        )

    if not any("demo-banner-yandex" in read(p) for p in gradle_files):
        warnings.append(
            "В build.gradle.kts не найден demo-banner-yandex для debug — "
            "проверьте BuildConfig.BANNER_AD_UNIT_ID"
        )

    if not has_consent:
        warnings.append("Не найден YandexAds.setUserConsent до initialize()")
    if not has_initialize:
        warnings.append("Не найдена инициализация YandexAds.initialize()")
    if not has_rate:
        warnings.append("Не найдена кнопка «Оценить в RuStore» (openRuStoreListing)")
    if not has_privacy:
        warnings.append("Не найден PrivacyPolicyDialog")
    if not banner_visible:
        notes.append(
            "В AdBanner не найден параметр visible: Boolean = true — "
            "скрывать баннер нужно контейнером, не удаляя его из композиции"
        )

    print(f"Проверено файлов: {len(files)} ({root})\n")

    if errors:
        print("ОШИБКИ (исправить до релиза):")
        for item in errors:
            print(f"  [x] {item}")
        print()

    if warnings:
        print("ПРЕДУПРЕЖДЕНИЯ (проверить глазами):")
        for item in warnings:
            print(f"  [!] {item}")
        print()

    if notes:
        print("К СВЕДЕНИЮ:")
        for item in notes:
            print(f"  [-] {item}")
        print()

    if not errors and not warnings:
        print("Явных проблем не найдено. Всё равно проверьте баннер, согласие "
              "и кнопку оценки на устройстве.")

    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
