"""Интерактивная игра-чат с AI-ботом на базе Gemini.

Цикл принимает ввод пользователя, отправляет его модели
и отображает ответ бота с сохранением истории диалога.
"""

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.chat_history import InMemoryChatMessageHistory
from prompts.game import game_template

load_dotenv()

# Модель Gemini с таймаутом 120 сек и без повторных попыток
model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    timeout=120,
    max_retries=0
)

# Хранилище истории чата в памяти
history = InMemoryChatMessageHistory()

# Основной цикл диалога
while True:
    text = input("Введите текст: ")

    # Пустой ввод — выход из программы
    if text == "":
        break

    # Сообщение пользователя
    human_message = HumanMessage(content=text)

    # Формируем полный промпт: системное сообщение + история + текущий ввод
    messages = game_template.format_messages() + history.messages + [human_message]

    # Отправляем запрос модели
    response = model.invoke(messages)
    print("🤖Бот :", response.content)

    # Сохраняем в историю сообщение пользователя и ответ бота
    history.add_message(human_message)
    history.add_message(AIMessage(content=response.content))

    # Сброс истории при победе
    if "выиграл" in text.lower():
        history.clear()