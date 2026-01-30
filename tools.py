from langchain.agents import tool
from database import DocumentDatabase

db = DocumentDatabase()
db.load_existing()


@tool
def search_resume(query: str) -> str:
    """Ищет информацию в резюме пользователя.
    Используй для вопросов о навыках, опыте, образовании кандидата."""
    results = db.search(query, k=3, filter_type="resume")
    if not results:
        return "Резюме не загружено или информация не найдена"
    return "\n---\n".join([doc.page_content for doc in results])


@tool
def search_vacancies(query: str) -> str:
    """Ищет информацию по вакансиям.
    Используй для вопросов о требованиях, зарплатах, компаниях."""
    results = db.search(query, k=4, filter_type="vacancy")
    if not results:
        return "Вакансии не загружены или информация не найдена"
    return "\n---\n".join([doc.page_content for doc in results])


@tool
def compare_skills(vacancy_name: str) -> str:
    """Сравнивает навыки из резюме с требованиями вакансии.
    Показывает совпадения и пробелы."""
    resume_info = db.search("навыки опыт технологии", k=3, filter_type="resume")
    vacancy_info = db.search(f"{vacancy_name} требования навыки", k=3, filter_type="vacancy")

    if not resume_info:
        return "Сначала загрузи резюме"
    if not vacancy_info:
        return f"Вакансия '{vacancy_name}' не найдена"

    resume_text = "\n".join([doc.page_content for doc in resume_info])
    vacancy_text = "\n".join([doc.page_content for doc in vacancy_info])

    return f"""
НАВЫКИ ИЗ РЕЗЮМЕ:
{resume_text}

ТРЕБОВАНИЯ ВАКАНСИИ:
{vacancy_text}

Проанализируй совпадения и пробелы.
"""


@tool
def generate_cover_letter(vacancy_name: str, style: str = "formal") -> str:
    """Собирает информацию для написания сопроводительного письма.
    style: formal (формальный) или casual (неформальный)"""
    resume_info = db.search("опыт достижения проекты", k=3, filter_type="resume")
    vacancy_info = db.search(vacancy_name, k=2, filter_type="vacancy")

    resume_text = "\n".join([doc.page_content for doc in resume_info]) if resume_info else "Нет данных"
    vacancy_text = "\n".join([doc.page_content for doc in vacancy_info]) if vacancy_info else "Нет данных"

    return f"""
Напиши сопроводительное письмо в стиле: {style}

О КАНДИДАТЕ:
{resume_text}

О ВАКАНСИИ:
{vacancy_text}
"""


def get_all_tools():
    return [search_resume, search_vacancies, compare_skills, generate_cover_letter]
