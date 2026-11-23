# Data model

<!-- Key entities and relationships only, taken from the real schema (migrations, ORM models, SQL). The example below is a placeholder. -->

```mermaid
erDiagram
  CUSTOMER ||--o{ ORDER : places
  ORDER ||--|{ ORDER_ITEM : contains
  PRODUCT ||--o{ ORDER_ITEM : "is ordered as"
```

| Entity | Meaning |
|---|---|
| CUSTOMER | <!-- one line --> |
