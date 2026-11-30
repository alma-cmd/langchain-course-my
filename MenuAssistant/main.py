from dotenv import load_dotenv
load_dotenv()
from MenuAssistant.prompts import choice_template, chef_template
from MenuAssistant.models import choice_model, recipe_model



# Выбор блюд
text = input("Для чего предложить блюда: ")
choice_template = choice_template.partial(num=5)
choice_prompt = choice_template.format_messages(text=text)
choise_response = choice_model.invoke(choice_prompt)

for i, dish in enumerate(choise_response.dishes):
     print(f"{i+1}. {dish}")

num = input("\nВыберите номер блюда(1-5): ")
num = int(num.strip()) - 1

# Приготовление
chef_prompt = chef_template.format_messages(dish=choise_response.dishes[num])
recipe_response = recipe_model.invoke(chef_prompt)

print(f"\n# Готовим {recipe_response.name}")
print()
print(f"## Ингредиенты\n")

for i, ingredient in enumerate(recipe_response.ingredients, start=1):
     print(f"{i}. {ingredient}")

print()
print(f"## Рецепт\n")
for i, step in enumerate(recipe_response.steps, start=1):
     print(f"{i}. {step}")