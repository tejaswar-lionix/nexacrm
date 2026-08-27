# PostgreSQL Database Schema & Entity Relationship Model

## Relational Model

```mermaid
erDiagram
    ORGANIZATIONS ||--o{ USERS : contains
    ORGANIZATIONS ||--o{ LEADS : owns
    ORGANIZATIONS ||--o{ ACCOUNTS : manages
    ORGANIZATIONS ||--o{ DEALS : tracks
    ACCOUNTS ||--o{ CONTACTS : employs
    ACCOUNTS ||--o{ DEALS : negotiates
    DEALS ||--o{ ACTIVITIES : logs
    DEALS ||--o{ TASKS : schedules
```

