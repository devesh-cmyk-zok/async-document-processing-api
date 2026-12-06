
flowchart TD
    A[Client / Swagger UI]
    B[FastAPI Application]
    C[Document Router]
    D[Document Service]
    E[(PostgreSQL)]
    F[Celery Task]
    G[(Redis Broker)]
    H[Celery Worker]
    I[PDF Processing Service]
    J[PDF Extraction Service]
    K[(Redis Result Backend)]

    A --> B
    B --> C
    C --> D
    D --> E
    C --> F
    F --> G
    G --> H
    H --> I
    I --> J
    J --> E
    H --> K
