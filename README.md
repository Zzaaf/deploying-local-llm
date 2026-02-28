---
marp: true
_class: invert
_backgroundColor: #4520ab;
_paginate: skip;
_header: ""
---

<style>
img[alt~="center"] {
  display: block;
  margin: 0 auto;
}


h1 {
  position: absolute;
  left: 80px;
  top: 40px;
  color:rgb(255, 255, 255);
  font-size: 28pt
}

h2 {
  position: absolute;
  left: 80px;
  top: 160px;
  color:rgb(255, 255, 255);
  font-size: 24pt
}

h3 {
  position: absolute;
  left: 80px;
  top: 40px;
  color: #4520ab;
  font-size: 24pt
}

a {
  color: #4520ab;
}

header {
    height: 675px;
    right: 20px;
    margin-bottom: 80px;
}
header img {
    height: 60px;
    float: right;
}
</style>

# 🖥️ Развертывание собственной LLM с HTTP API

## 📋 Обсуждаемые темы:

- 🧠 Обзор актуальных LLM (10 минут)
- 📊 Тренды и ключевые модели для локального запуска (10 минут)
- 🏠 Вариант А: Локальный сервер (Ollama + FastAPI) (20 минут)
- ☁️ Вариант Б: Удаленный сервер (VPS + Docker + Nginx) (20 минут)
- 💡 Заключение и рекомендации по выбору модели (5 минут)

---

<!--- backgroundColor: white --->
<!--- paginate: true --->

### 🌐 О чём эта лекция?

Развертывание собственной LLM с HTTP API — отличный способ получить **независимость от облачных провайдеров** и **полный контроль над своими данными**.

В этом материале представлены:
- 📋 **Два детальных плана** — для локального и удалённого развертывания
- 🧠 **Обзор актуальных моделей** — чтобы сделать осознанный выбор под ваше железо и задачи
- 🔌 **Готовый код** — для запуска HTTP API, совместимого с форматом OpenAI

---

### 🧠 Тренды 2026: Специализация и Эффективность

Эпоха «одной модели, чтобы править всеми» уходит в прошлое. Сейчас модели делятся на **два основных типа:**

**1️⃣ Модели для глубоких рассуждений (Reasoning):**
- Тратят больше времени на «размышления»
- Идеальны для математики, логики, сложного анализа кода
- Примеры: **DeepSeek-R1**, **Qwen3** (режим thinking)

**2️⃣ Модели для скорости и «действий» (Agentic):**
- Оптимизированы для быстрого выполнения задач, работы с инструментами
- Идеальны для написания и отладки кода, агентных пайплайнов
- Примеры: **Llama 4**, **Gemma 3**, **CodeQwen**

---

### ⚙️ Архитектура MoE: больше параметров — меньше затрат

Большинство современных моделей используют архитектуру **Mixture of Experts (MoE)**.

**Как это работает:**
- Модель имеет огромное количество суммарных параметров (например, 235B)
- При решении каждой конкретной задачи активируется лишь малая часть (например, 22B)
- Это **экономит память и вычислительные ресурсы** без потери качества

**Практический результат:** модели, которые ещё вчера требовали дата-центр, сегодня запускаются на одном GPU или даже на CPU.

---

### 📊 Ключевые модели для локального развертывания

| Модель | Разработчик | Сильные стороны | RAM/VRAM |
| :--- | :--- | :--- | :--- |
| **DeepSeek-R1** | DeepSeek | Математика, логика, программирование. Reasoning на основе RL | От ~8 GB (14B) до ~400 GB (671B MoE) |
| **Qwen3 (235B-A22B)** | Alibaba | Многоязычность, русский язык, два режима: thinking и fast | 24–48 GB VRAM (активных 22B) |
| **Gemma 3 / Gemma 3n** | Google DeepMind | Отличное соотношение качества и размера. Легко на домашнем ПК | 2B, 9B, 27B |

---

### 📊 Ключевые модели для локального развертывания

| Модель | Разработчик | Сильные стороны | RAM/VRAM |
| :--- | :--- | :--- | :--- |
| **Llama 4** | Meta | Баланс reasoning/скорость. Огромное сообщество, поддержка Ollama | От 8B до 405B+ |
| **TinyLlama** | Community | Проверка связок при минимуме ресурсов | 1.1B (~1–2 GB RAM) |

---

### 🗺️ Два варианта развертывания

На выходе обоих вариантов — **эндпоинт, совместимый с форматом OpenAI**, что позволяет подключать любые инструменты: OpenWebUI, Continue.dev, Cursor и др.

| | Вариант А: Локальный | Вариант Б: Удалённый (VPS) |
| :--- | :--- | :--- |
| **Стек** | Ollama + FastAPI | Linux + Docker + Ollama + FastAPI + Nginx |
| **Сложность** | 🟢 Низкая | 🟡 Средняя |
| **Время** | 30–60 минут | 1–2 часа |
| **Подходит для** | Разработка, тестирование | Продакшн, командная работа, 24/7 доступ |

---

### 🏠 Вариант А: Локальный сервер

**Шаг 1 — Установка движка (Ollama):**

- Скачайте и установите Ollama с официального сайта для вашей ОС (Windows, macOS, Linux):
  👉 https://ollama.com
- Ollama берёт на себя управление моделью, её загрузку в память и оптимизацию (в т.ч. поддержку GPU)

**Требования к железу:**
- Минимум: 8 GB RAM (для моделей 1B–7B на CPU)
- Рекомендуется: GPU с 8–16 GB VRAM (для моделей 7B–14B)
- Комфортно: 24+ GB VRAM (для моделей 30B+)

---

### 🏠 Вариант А: Загрузка модели

**Шаг 2 — Загрузка и запуск модели:**

Откройте терминал и выполните команду:

```bash
ollama run qwen3:14b
```

или

```bash
ollama run deepseek-r1:14b
```

Команда скачает модель и запустит с ней диалог в консоли для проверки. Для выхода используйте `/bye`.

Просмотр всех доступных моделей: https://ollama.com/library

---

### 🏠 Вариант А: HTTP API — Способ 1 (встроенный)

**Шаг 3 — Способ 1 (самый простой): встроенный сервер Ollama**

После установки Ollama уже запускает фоновый сервер на `http://localhost:11434`.

Сервер предоставляет API для генерации (`/api/generate`) и чата (`/api/chat`).

**Проверка через curl:**
```bash
curl http://localhost:11434/api/generate -d '{
  "model": "qwen3:14b",
  "prompt": "Почему небо голубое?"
}'
```

✅ Не требует написания кода — готово к использованию сразу после установки.

---

### 🏠 Вариант А: HTTP API — Способ 2 (FastAPI)

**Шаг 3 — Способ 2 (гибкий): прокси-сервер на FastAPI**

```python
from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen3:14b"

class PromptRequest(BaseModel):
    prompt: str

@app.post("/v1/completions")
async def generate_text(request: PromptRequest):
    payload = {"model": MODEL_NAME, "prompt": request.prompt, "stream": False}
    response = requests.post(OLLAMA_URL, json=payload)
    return {"response": response.json().get("response", "")}
```

Запуск: `uvicorn main:app --host 0.0.0.0 --port 8000`

---

### 🏠 Вариант А: Тестирование

**Шаг 4 — Тестирование через Python:**

```python
import requests

response = requests.post(
    "http://localhost:8000/v1/completions",
    json={"prompt": "Напиши хокку про весну"}
)
print(response.json())
```

**Или через curl:**
```bash
curl -X POST http://localhost:8000/v1/completions \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Напиши хокку про весну"}'
```

---

### ☁️ Вариант Б: Удалённый сервер (VPS)

**Шаг 1 — Подготовка сервера:**

- Арендуйте VPS. Минимальные рекомендации: **4 CPU, 16 GB RAM, 20 GB SSD**
- Для комфортной работы с моделями 7B–14B нужен GPU (NVIDIA T4 или лучше)
- Подключитесь по SSH и обновите систему:

```bash
sudo apt update && sudo apt upgrade -y
```

**Шаг 2 — Установка Docker:**

```bash
curl -fsSL https://get.docker.com -o get-docker.sh && sudo sh get-docker.sh
```

Для поддержки GPU дополнительно установите драйверы NVIDIA и `nvidia-container-toolkit`.

---

### ☁️ Вариант Б: Настройка Ollama на сервере

**Шаг 3 — Установка Ollama с поддержкой удалённого доступа:**

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Отредактируйте сервис, чтобы Ollama слушала все интерфейсы:

```bash
sudo systemctl edit ollama.service
```

Добавьте в открывшемся редакторе:

```ini
[Service]
Environment="OLLAMA_HOST=0.0.0.0"
```

```bash
sudo systemctl restart ollama
ollama pull deepseek-r1:14b
```

---

### ☁️ Вариант Б: Docker-образ для API

**Шаг 4 — Структура проекта:**

```
my-llm-server/
├── Dockerfile
├── main.py
└── requirements.txt
```

**`Dockerfile`:**
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

### ☁️ Вариант Б: Деплой и тестирование

**Шаг 5 — Сборка и запуск контейнера:**

```bash
docker build -t llm-api .
docker run -d --name llm-api-container -p 8000:8000 llm-api
```

Для продакшна: настройте **Nginx** как reverse proxy (порты 80/443 → 8000) и добавьте **SSL-сертификаты** через Let's Encrypt.

**Шаг 6 — Тестирование с удалённой машины:**

```bash
curl http://<IP-вашего-сервера>:8000/v1/completions \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Привет!"}'
```

⚠️ Настройте файрвол (UFW): открыть только 80/443, закрыть остальные порты.

---

### 💡 Заключение и рекомендации

**Выбор сценария:**
- 🚀 **Быстрый старт без кода** → **Ollama + встроенный API** на локальном ПК
- 🔧 **Кастомизация и авторизация** → надстройте **FastAPI-прокси** поверх Ollama
- 🏭 **Продакшн на VPS** → **Docker + Nginx + SSL**, рассмотрите **OpenWebUI** (веб-интерфейс + RAG)

**Выбор модели:**
- 🧮 Математика и логика → **DeepSeek-R1**
- 🌍 Универсальная с русским языком, два режима (thinking/fast) → **Qwen3**
- 💻 Много кода → **CodeQwen** или **DeepSeek-Coder**
- 🏠 Слабое железо, тестирование → **Gemma 3 (2B–9B)** или **TinyLlama**

---

### 🎉 Спасибо за внимание!

> Вы получили инструменты — но опыт начинается с практики... 🔥
>
> 🎓 **Исследуйте** — пробуйте разные модели, экспериментируйте с параметрами
> 🔎 **Углубляйтесь** — RAG, fine-tuning, квантование открывают новые возможности
> 🚀 **Создавайте** — даже простой локальный API лучше теории
>
> Это невозможно, пока вы это не сделаете!
>
> Успехов!
