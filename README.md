# 🚀 Task API

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker&logoColor=white)](https://docs.docker.com/compose/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

RESTful API для управления транзакциями с современной архитектурой и контейнеризацией.

---

## ✨ Особенности

- 🔒 **Безопасность**: Non-root контейнер, переменные окружения
- 📦 **Лёгкий образ**: Multi-stage Dockerfile (~150MB)
- 💾 **Персистентность**: Docker volumes для сохранения данных
- 🏥 **Health checks**: Автоматический мониторинг готовности
- 🧪 **Тесты**: Покрытие критического функционала
- 📄 **Автодокументация**: Swagger UI на `/docs`

---

## 🛠 Технологический стек

| Категория | Технологии |
|-----------|------------|
| **Backend** | FastAPI, Uvicorn |
| **Database** | SQLite (SQLAlchemy ORM) |
| **Validation** | Pydantic v2 |
| **Containerization** | Docker, Docker Compose |
| **Testing** | pytest, TestClient |
| **CI/CD** | GitHub Actions (опционально) |

---

## 📋 Требования

- Python 3.12+
- Docker & Docker Compose (для контейнеризации)

---

## 🚀 Быстрый старт

### 🐳 Docker Compose (рекомендуется)

```bash
# Клонировать репозиторий
git clone https://github.com/alfonzino1/Task_Api.git
cd Task_Api

# Запустить сервис
docker compose up --build -d

# Проверить статус
docker compose ps
