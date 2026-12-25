from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

BASE_DIR = Path(__file__).parent

st.set_page_config(
    page_title="SeasonQuest — Year After Year (Spotlight 5)",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
      .block-container { padding-top: 1.2rem; padding-bottom: 2rem; }
      iframe { border-radius: 16px; border: 1px solid #d6e0ee; background: #fff; }
    </style>
    """,
    unsafe_allow_html=True,
)

VERSION_FILES = {
    "Final Project — SeasonQuest (03_final_project.html)": {
        "file": BASE_DIR / "03_final_project.html",
        "height": 900,
        "desc": "Итоговый проект: 6 режимов (3D Flashcards с озвучкой, Smart Quiz с режимом 2 команд, Match Race, Write & Spell, 3-этапный Season Escape + Speaking Challenge, Progress & Teacher Hub).",
    },
    "Improved Version — v2 (02_improved_version.html)": {
        "file": BASE_DIR / "02_improved_version.html",
        "height": 780,
        "desc": "Улучшенная версия после 4 уточняющих промптов: уровни Core (A1) / Challenge (A2), объяснения ошибок, Matching, Gap-fill с защитой от пустого ввода и клавиатурное управление.",
    },
    "First Version — v1 (01_first_version.html)": {
        "file": BASE_DIR / "01_first_version.html",
        "height": 640,
        "desc": "Базовый первый прототип: простые карточки (8 слов) и квиз (8 вопросов).",
    },
}

with st.sidebar:
    st.title("🌤️ SeasonQuest")
    st.caption("Spotlight 5 · Module 7: Year After Year · CEFR A1–A2")
    selected_label = st.radio("Выберите версию ресурса:", list(VERSION_FILES.keys()), index=0)
    st.divider()
    st.subheader("Скачать комплект для сдачи")
    for name, fname in [
        ("01_first_version.html", "01_first_version.html"),
        ("02_improved_version.html", "02_improved_version.html"),
        ("03_final_project.html", "03_final_project.html"),
        ("REPORT_AND_PROMPTS.md", "REPORT_AND_PROMPTS.md"),
    ]:
        fpath = BASE_DIR / fname
        if fpath.exists():
            st.download_button(
                label=f"⬇️ {name}",
                data=fpath.read_bytes(),
                file_name=name,
                mime="text/html" if name.endswith(".html") else "text/markdown",
                use_container_width=True,
            )

tab_game, tab_prompts, tab_report = st.tabs([
    "🎮 Интерактивная игра",
    "📝 Промпты (Vibe Coding)",
    "📋 Чек-лист и методический паспорт",
])

with tab_game:
    info = VERSION_FILES[selected_label]
    st.info(info["desc"])
    html_content = info["file"].read_text(encoding="utf-8")
    components.html(html_content, height=info["height"], scrolling=True)

report_path = BASE_DIR / "REPORT_AND_PROMPTS.md"
report_text = report_path.read_text(encoding="utf-8") if report_path.exists() else ""

with tab_prompts:
    st.markdown("### Все использованные промпты")
    if "## 2. Промпт для 01_first_version.html" in report_text:
        part = report_text.split("## 2. Промпт для 01_first_version.html")[1].split("## 5. Чек-лист качества")[0]
        st.markdown("## 2. Промпт для 01_first_version.html" + part)
    else:
        st.markdown(report_text)

with tab_report:
    if "## 5. Чек-лист качества" in report_text:
        part = report_text.split("## 5. Чек-лист качества")[1]
        st.markdown("## 5. Чек-лист качества" + part)
    else:
        st.markdown(report_text)
