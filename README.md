# langchain-course-my

Учебный проект по LangChain и интеграции с LLM (GigaChat, Gemini, OpenAI, YandexGPT).

## Зависимости

```toml
gigachat>=0.2.4
langchain
langchain-anthropic
langchain-community
langchain-core
langchain-deepseek
langchain-gigachat
langchain-google-genai
langchain-openai
pydantic
python-dotenv
```

## Структура проекта

```
langchain-course-my/
??? MenuAssistant/          # Ассистент по выбору блюд и рецептам
?   ??? main.py             # Точка входа
?   ??? chains.py           # LangChain-цепочки
?   ??? callbacks.py        # Callback-хендлеры
?   ??? models.py           # LLM-модели
?   ??? parsers.py          # Парсеры и трансформеры
?   ??? prompts.py          # Промпт-шаблоны
?   ??? schemas.py          # Pydantic-схемы
??? YandexGPT/              # Интеграция с YandexGPT
?   ??? main.py             # Точка входа
?   ??? models.py           # Модель YandexGPT
??? prompts/                # Файлы промптов
?   ??? system.txt          # Системный промпт
?   ??? game.txt            # Промпт для игры
?   ??? game.py             # Шаблон игры
??? schemas/                # Общие схемы
?   ??? translates.py       # Pydantic-схема переводов
??? main.py                 # Перевод текста на 3 языка (Gemini)
??? game.py                 # Интерактивная игра "угадай число" (Gemini)
??? gigamodels.py           # Список моделей GigaChat
??? check_models.py         # Поиск моделей OpenAI через ProxyAPI
??? test_pro_model.py       # Тест модели GPT-5.4-Pro
??? pyproject.toml          # Конфигурация проекта
??? uv.lock                 # Блокировка зависимостей (uv)
```

---

## Модули

### 1. `main.py` — Перевод текста на три языка

**Назначение:** Вводит текст от пользователя и переводит его на три языка с помощью Gemini.

**Ключевые компоненты:**
- **Промпт:** `ChatPromptTemplate` с системным сообщением из `prompts/system.txt` (`Ты специалист по {lang} языкам`) и стилем общения.
- **Модель:** `ChatGoogleGenerativeAI` с моделью `gemini-3.5-flash-lite`.
- **Структурированный вывод:** `TranslatedText` (Pydantic) через `with_structured_output(..., strict=True)`.
- **Схема:** `TranslatedText.translates` — список `Translation{language, text}`.

**Использование:**
```
Введите текст: Привет
     романским: ...
    (другой): ...
   (третий): ...
```

---

### 2. `game.py` — Интерактивная игра "Угадай число"

**Назначение:** Игра "угадай число от 1 до 100" с AI-ботом. Бот задаёт вопросы (больше/меньше), чтобы угадать число пользователя.

**Ключевые компоненты:**
- **Промпт:** Системное сообщение из `prompts/game.txt` — бот должен угадать загаданное число.
- **Модель:** `ChatGoogleGenerativeAI` (`gemini-3.5-flash-lite`).
- **История:** `InMemoryChatMessageHistory` — сохраняет контекст диалога.
- **Цикл:** `while True` — принимает ввод, отправляет модели, выводит ответ.
- **Сброс:** Ввод слова "выиграл" очищает историю.

**Использование:**
```
Введите текст: 50
?Бот : Больше или меньше 75?
```

---

### 3. `MenuAssistant/` — Ассистент по выбору блюд

**Назначение:** Предлагает блюда на основе контекста и генерирует рецепты в Markdown.

#### 3.1 `main.py` — Точка входа

Запрашивает контекст ("для чего предложить блюда"), вызывает `dishes_chain`, выводит список блюд.

#### 3.2 `chains.py` — LangChain-цепочки

```python
# Цепочка выбора блюд
dishes_chain = choice_prompt | choice_model | sort_dishes_func

# Цепочка рецепта
recipe_chain = chef_prompt | recipe_model | make_markdown_func

# Супер-цепочка: блюда ? случайное блюдо ? рецепт
super_chain = dishes_chain | random_dish | dish_to_dict | recipe_chain
```

**Fallback:** При ошибке Gemini (`ConnectionError`, `TimeoutError`, `ChatGoogleGenerativeAIError`) автоматически переключается на GPT-4.1-mini.

#### 3.3 `models.py` — LLM-модели

| Модель | Название | Роль |
|--------|----------|------|
| `gemini_model` | `gemini-3.1-flash-lite` | Основная |
| `gpt_model` | `gpt-4.1-mini` | Fallback |

Обе настроены с `temperature=0`, `max_retries=0`, `timeout=120`.

#### 3.4 `schemas.py` — Pydantic-схемы

```python
class GeneratedMenu(BaseModel):
    dishes: list[str]  # Список блюд

class GeneratedRecipe(BaseModel):
    name: str          # Название рецепта
    ingredients: list[str]  # Ингредиенты
    steps: list[str]         # Шаги приготовления
```

#### 3.5 `prompts.py` — Промпт-шаблоны

| Промпт | Описание |
|--------|----------|
| `choice_prompt` | "Ты ассистент по выбору блюд для готовки дома. Предложи {num} вариантов блюд." |
| `chef_prompt` | "Ты домашний повар. Предложи простой рецепт со списком ингредиентов и шагами." |

#### 3.6 `parsers.py` — Парсеры и трансформеры

| Функция | Описание |
|---------|----------|
| `sort_dishes_func` | Сортирует список блюд |
| `make_markdown_func` | Форматирует рецепт в Markdown |
| `random_dish` | Выбирает случайное блюдо |
| `dish_to_dict` | Конвертирует название в `{"dish": ...}` |

#### 3.7 `callbacks.py` — Callback-хендлеры

| Класс | Описание |
|-------|----------|
| `BaseCallback` | Логирование начала/конца цепочек и запросов к LLM |
| `ErrorHandler` | Перехват ошибок в цепочках |

---

### 4. `YandexGPT/` — Интеграция с YandexGPT

#### 4.1 `models.py`

```python
gpt_model = ChatOpenAI(
    model="gpt://b1giaff96gld1lcrpavf/yandexgpt-5-pro/latest",
    temperature=0, timeout=120, max_retries=0
)
```

#### 4.2 `main.py`

Простой чат-шаблон: вводит вопрос ? отправляет в YandexGPT ? выводит ответ.

---

### 5. Утилиты

#### `gigamodels.py`
Выводит список всех доступных моделей GigaChat через `client.get_models()`.

#### `check_models.py`
Проверяет доступные модели OpenAI через прокси ProxyAPI. Фильтрует модели с префиксом `openai/` и ищет GPT-5.

#### `test_pro_model.py`
Тестирует модель `openai/gpt-5.4-pro` через прямой вызов `chat/completions` API ProxyAPI.

---

### 6. Общие схемы

#### `schemas/translates.py`

```python
class Translation(BaseModel):
    language: str  # Язык
    text: str      # Перевод

class TranslatedText(BaseModel):
    translates: list[Translation]  # Список переводов
```

---

## Запуск

```bash
# Установка зависимостей (uv)
uv sync

# Запуск модулей
python main.py                  # Перевод текста
python game.py                  # Игра "угадай число"
python gigamodels.py            # Список GigaChat моделей
python check_models.py          # Поиск OpenAI моделей
python test_pro_model.py        # Тест GPT-5.4-Pro
python MenuAssistant/main.py    # Ассистент по блюдам
python YandexGPT/main.py        # YandexGPT чат
```

Необходим `.env` файл с API-ключами (`OPENAI_API_KEY`, `GIGACHAT` и др.).
