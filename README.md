# SeasonQuest: Year After Year (Spotlight 5)

Интерактивный образовательный веб-тренажёр по английскому языку (5 класс, **Spotlight 5, Module 7: «Year After Year»**, CEFR **A1–A2**), выполненный по требованиям курса **Vibe Coding**.

## Что внутри

- **`01_first_version.html`** — первый автономный прототип (8 карточек + базовый квиз).
- **`02_improved_version.html`** — улучшенная версия после 4 итераций доработки (Core A1 / Challenge A2, объяснения ошибок, Matching, Gap-fill, клавиатура).
- **`03_final_project.html`** — итоговый продукт **SeasonQuest**:
  - 6 режимов: **Flashcards 3D** (озвучка `en-GB` 1.0x / 0.72x, избранное, интервальное повторение, сетка 12 месяцев), **Smart Quiz** (Solo и **2-Team Battle**, таймер, разбор ошибок), **Match Race** (на время с личным рекордом), **Write & Spell** (Gap-fill + правописание с подсказками), **Season Escape** (3 этапа: *Month Compass*, *Grammar Detective*, *Forecast & Speaking Challenge* 45s), **Progress & Teacher Hub** (XP, 6 значков, сложные слова, сценарий урока для учителя).
  - Динамическое переключение **4 сезонных тем** (*Winter / Spring / Summer / Autumn*).
  - **0 внешних библиотек / CDN**, 100% офлайн-работа, 0 сбора персональных данных.
- **`app.py`** — веб-приложение на **Streamlit** для онлайн-демонстрации всех трёх версий, скачивания файлов и просмотра отчёта.
- **`REPORT_AND_PROMPTS.md`** — полный отчёт для сдачи: промпты, таблицы Практических работ № 1–2, чек-лист «До/После» и Методический паспорт ресурса.

## Локальный запуск

Любой `.html`-файл открывается двойным кликом в браузере (интернет не нужен).

Запуск через Streamlit:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Деплой на Streamlit Community Cloud

1. Откройте [share.streamlit.io](https://share.streamlit.io) и войдите через GitHub.
2. Нажмите **New app**.
3. Выберите этот репозиторий, ветку `main` и файл **`app.py`**.
4. Нажмите **Deploy** — через минуту вы получите готовую публичную ссылку!
