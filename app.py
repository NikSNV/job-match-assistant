import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from database import DocumentDatabase
from tools import get_all_tools

load_dotenv()

db = DocumentDatabase()
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

system_prompt = """Ты — AI-помощник по поиску работы.

Твои возможности:
1. Отвечать на вопросы по резюме пользователя
2. Искать и анализировать вакансии
3. Сравнивать навыки кандидата с требованиями
4. Помогать писать сопроводительные письма
5. Давать советы по улучшению резюме

Всегда используй инструменты для получения актуальной информации.
Отвечай на русском языке.
Будь конкретным и полезным."""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    MessagesPlaceholder("chat_history"),
    ("human", "{input}"),
    MessagesPlaceholder("agent_scratchpad"),
])

tools = get_all_tools()
agent = create_openai_tools_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True)


def chat(user_input: str, history: list = None):
    if history is None:
        history = []
    result = executor.invoke({
        "input": user_input,
        "chat_history": history
    })
    return result["output"]


def main():
    print("=" * 50)
    print("🎯 Job Match Assistant")
    print("=" * 50)
    print("\nКоманды:")
    print("  /load resume <путь>  — загрузить резюме")
    print("  /load vacancy <путь> — загрузить вакансию")
    print("  /add vacancy         — добавить вакансию текстом")
    print("  /quit                — выход")
    print("=" * 50)

    db.load_existing()

    history = []

    while True:
        user_input = input("\n👤 Вы: ").strip()

        if not user_input:
            continue

        if user_input == "/quit":
            print("👋 Пока!")
            break

        elif user_input.startswith("/load resume"):
            path = user_input.replace("/load resume", "").strip()
            if os.path.exists(path):
                db.load_pdf(path, doc_type="resume")
            else:
                print(f"❌ Файл не найден: {path}")

        elif user_input.startswith("/load vacancy"):
            path = user_input.replace("/load vacancy", "").strip()
            if os.path.exists(path):
                db.load_pdf(path, doc_type="vacancy")
            else:
                print(f"❌ Файл не найден: {path}")

        elif user_input == "/add vacancy":
            print("Вставь текст вакансии (пустая строка = конец):")
            lines = []
            while True:
                line = input()
                if line == "":
                    break
                lines.append(line)
            vacancy_text = "\n".join(lines)
            source = input("Название компании/вакансии: ")
            db.load_text(vacancy_text, doc_type="vacancy", source=source)
            print(f"✅ Вакансия '{source}' добавлена")

        else:
            response = chat(user_input, history)
            print(f"\n🤖 Ассистент: {response}")


if __name__ == "__main__":
    main()
