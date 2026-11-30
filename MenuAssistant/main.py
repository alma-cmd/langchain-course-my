from unittest import result

from dotenv import load_dotenv
load_dotenv()
from MenuAssistant.models import gigachat_model

from MenuAssistant.chains import dishes_chain
from MenuAssistant.callbacks import ErrorHandler

# Выбор блюда
text = input("Для чего предложить блюда: ")
dishes = dishes_chain.invoke({"text": text}, config={"callbacks": [ErrorHandler()]})

for i, dish in enumerate(dishes):
     print(f"{i+1}. {dish}")

# result = gigachat_model.invoke("Что такое Langchain в одном предложении?")
#
# print(result.content)