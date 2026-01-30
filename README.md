# 🎯 Job Match Assistant

AI-помощник для поиска работы на основе RAG и LLM-агентов.

## Возможности

- 📄 Загрузка и анализ резюме (PDF)
- 💼 Поиск по вакансиям
- 🔍 Сравнение навыков с требованиями
- ✉️ Генерация сопроводительных писем
- 💡 Рекомендации по улучшению резюме

## Технологии

- Python 3.10+
- LangChain
- OpenAI API (модель gpt-4o-mini)
- ChromaDB (векторная база)
- Streamlit (веб-интерфейс)

## Установка

```bash
git clone https://github.com/username/job-match-assistant
cd job-match-assistant
pip install -r requirements.txt
```

Создайте файл `.env` с API-ключом OpenAI:

```bash
echo "OPENAI_API_KEY=sk-..." > .env
```

## Запуск

CLI:

```bash
python app.py
```

Веб-интерфейс:

```bash
streamlit run streamlit_app.py
```

## Архитектура

Проект использует RAG (Retrieval-Augmented Generation):

1. Документы разбиваются на чанки
2. Чанки превращаются в эмбеддинги
3. При запросе ищутся релевантные куски
4. LLM генерирует ответ на основе контекста

Инструменты агента:

- `search_resume` — поиск по резюме
- `search_vacancies` — поиск по вакансиям
- `compare_skills` — сравнение навыков
- `generate_cover_letter` — подготовка данных для сопроводительного письма
