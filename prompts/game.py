"""Ўаблон промпта дл€ игры с AI-ботом.

—одержит системное сообщение (роль бота) из файла prompts/game.txt
и шаблон дл€ пользовательского ввода.
"""

from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate

# Ўаблон: системное сообщение из файла + placeholder дл€ ввода
# input_variables=[] Ч системный промпт не требует параметров
game_template = ChatPromptTemplate([
    SystemMessagePromptTemplate.from_template_file("prompts/game.txt", input_variables=[])
])

# Ўаблон дл€ динамического формировани€ сообщени€ пользовател€
human_prompt = HumanMessagePromptTemplate.from_template("{text}")