# 11. Safe Code Execution

Code execution outside a sandbox can modify the filesystem or host system. Run untrusted code in
an isolated container with limited permissions, restricted network access, no secrets, and a
bounded timeout.

![Sandbox boundaries](../diagrams/sandbox.svg)

```mermaid
flowchart LR
    Agent -->|code| Sandbox
    Sandbox -->|stdout/error| Agent
    Sandbox -. no access .-> Secrets
    Sandbox -. no access .-> Host
```

Docker is a container-based isolation tool. E2B and Firejail provide different sandboxing models.
No sandbox is a substitute for input validation and least-privilege design.
