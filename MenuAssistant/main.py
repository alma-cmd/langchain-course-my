from random import choice
from dotenv import load_dotenv
load_dotenv()
from MenuAssistant.chains import dishes_chain, recipe_chain

# Выбор блюд
text = input("Для чего предложить блюда: ")
dishes = dishes_chain.invoke({"text": text})

# for i, dish in enumerate(dishes):
#      print(f"{i+1}. {dish}")
#
# num = input("\nВыберите номер блюда(1-5): ")
# num = int(num.strip()) - 1

# Приготовление
# recipe = recipe_chain.batch([{"dish":d} for d in dishes])
# print(recipe)

recipes = recipe_chain.batch([{"dish":d} for d in dishes])
recipes = zip(dishes, recipes)
# [("название", "рецепт"), ..., "]
for name, recipe in recipes:
    with open(f"recipes/{name}.md", "w") as f:
        f.write(recipe)