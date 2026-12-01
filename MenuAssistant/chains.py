from pickletools import decimalnl_short

from MenuAssistant.prompts import choice_prompt, chef_prompt
from MenuAssistant.models import choice_model, recipe_model, choice_model_fallback
from MenuAssistant.parsers import sort_dishes_func, make_markdown_func, random_dish, dish_to_dict
from langchain_google_genai.chat_models import ChatGoogleGenerativeAIError


def get_dishes_chain(llm):
    return chef_prompt | llm | sort_dishes_func

dishes_chain = get_dishes_chain(choice_model)
dishes_chain_fallback = get_dishes_chain(choice_model_fallback)

dishes_chain = dishes_chain.with_fallbacks(
    [dishes_chain_fallback],
    exceptions_to_handle=([ConnectionError, TimeoutError, ChatGoogleGenerativeAIError])
)

recipe_chain = chef_prompt | recipe_model | make_markdown_func

super_chain = dishes_chain | random_dish | dish_to_dict | recipe_chain