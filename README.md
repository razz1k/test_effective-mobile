# Effective Mobile (nginx -> backend)

Структура проекта:
```text
├── backend/
│   ├── Dockerfile
│   └── app.py
├── nginx/
│   └── nginx.conf
├── docker-compose.yml
└── README.md
```

## Как запустить
Из корня проекта:
```bash
docker compose up --build
```

Если хотите в фоне:
```bash
docker compose up --build -d
```

## Как проверить
В отдельном терминале:
```bash
curl -s http://localhost/
```

Ожидаемый ответ (тело ответа):
```text
Hello from Effective Mobile!
```

## Как работает схема (nginx -> backend)
```mermaid
flowchart LR
  Client[curl -> localhost] -->|HTTP /| Nginx[nginx:80]
  Nginx -->|proxy_pass to backend:8080/| Backend[python http.server:8080]
```

