# Q&A Service API

API сервис для вопросов и ответов на FastAPI с PostgreSQL.

## 🚀 Функциональность

- ✅ Создание, получение и удаление вопросов
- ✅ Добавление ответов к вопросам  
- ✅ Получение и удаление ответов
- ✅ Каскадное удаление ответов при удалении вопроса
- ✅ Валидация входных данных
- ✅ Логирование операций
- ✅ Полная документация API (Swagger)

## 📋 API Endpoints

### Questions
- `GET /api/v1/questions/` - список всех вопросов
- `POST /api/v1/questions/` - создать новый вопрос
- `GET /api/v1/questions/{id}` - получить вопрос и все ответы на него
- `DELETE /api/v1/questions/{id}` - удалить вопрос (вместе с ответами)

### Answers
- `POST /api/v1/answers/questions/{id}/answers` - добавить ответ к вопросу
- `GET /api/v1/answers/{id}` - получить конкретный ответ
- `DELETE /api/v1/answers/{id}` - удалить ответ

## 🛠 Технологии

- **FastAPI** - современный фреймворк для API
- **SQLAlchemy** - ORM для работы с БД
- **PostgreSQL** - реляционная база данных
- **Docker** - контейнеризация приложения
- **Pydantic** - валидация данных и схемы

## 🐳 Запуск проекта

### Требования
- Docker
- Docker Compose

### Запуск
```bash
# Клонируйте репозиторий
git clone <repository-url>
cd qa_service

# Запустите приложение
docker-compose up