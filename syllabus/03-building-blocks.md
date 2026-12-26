# 3. Building Blocks

The primary model types are LLMs and other specialized AI models. Tools are APIs or local code
that give the model a way to act. Retrieval supplies relevant records or documents.

```mermaid
flowchart TB
    Models --> Tools
    Models --> Retrieval
    Tools --> World
    Retrieval --> Context
    Context --> Models
```
