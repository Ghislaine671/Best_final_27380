# PHASE 3 — Docker & Version Control

## Part A: Dockerizing AcademiQ

### What is Docker?
Docker packages an application and all its dependencies (runtime, libraries,
OS packages) into a portable unit called a **container**. Containers run
identically on any machine — developer laptop, CI server, or cloud VM.

### Dockerization Process (Step-by-Step)

**Step 1 — Write a Dockerfile**
The Dockerfile defines the container image. AcademiQ uses a **multi-stage
build** to keep the final image small:
- Stage 1 (`builder`): installs Python dependencies.
- Stage 2 (`runtime`): copies only the installed packages and source code.
A non-root user (`academiq`) is created for security.

**Step 2 — Write docker-compose.yml**
Docker Compose orchestrates the service, environment variables, port
mappings, and a named volume to persist the SQLite database outside the
container lifecycle.

**Step 3 — Build the image**
```bash
docker build -t academiq:latest .
```

**Step 4 — Run with Compose**
```bash
# Copy and configure environment
cp .env.example .env

# Start the application
docker compose up -d

# View logs
docker compose logs -f web

# Stop
docker compose down
```

**Step 5 — Verify**
```bash
# Health check
curl http://localhost:5000/auth/login

# Login test
curl -X POST http://localhost:5000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@nxu.edu","password":"admin123"}'
```

**Step 6 — Push to registry (optional)**
```bash
docker tag academiq:latest your-registry/academiq:v1.0.0
docker push your-registry/academiq:v1.0.0
```

---

## Part B: Version Control with Git

Git is the chosen VCS. It is free, distributed, and the industry standard.

### Setup & Configuration

**Step 1 — Install Git**
Download from https://git-scm.com/downloads and install.

**Step 2 — Configure identity**
```bash
git config --global user.name "Your Name"
git config --global user.email "you@nxu.edu"
```

**Step 3 — Initialise repository**
```bash
cd AcademiQ
git init
git add .
git commit -m "feat: initial AcademiQ prototype"
```

**Step 4 — Create remote repository**
Create a repository on GitHub/GitLab named `academiq`, then:
```bash
git remote add origin https://github.com/nxu/academiq.git
git branch -M main
git push -u origin main
```

**Step 5 — Branching strategy (Git Flow)**
```
main          ← production-ready code only
develop       ← integration branch
feature/*     ← new features (e.g. feature/workload-engine)
hotfix/*      ← urgent production fixes
release/*     ← release preparation
```

```bash
# Start a new feature
git checkout -b feature/feedback-module develop

# After development
git add .
git commit -m "feat(feedback): add KPI recalculation on submission"
git push origin feature/feedback-module
# Open Pull Request → develop
```

**Step 6 — Tagging releases**
```bash
git tag -a v1.0.0 -m "Phase 2 prototype release"
git push origin v1.0.0
```

### What Git Captures
| Artifact | Tracked? |
|----------|----------|
| Python source (`src/`) | ✅ |
| Tests (`tests/`) | ✅ |
| Dockerfile & Compose | ✅ |
| Requirements | ✅ |
| Documentation (`docs/`) | ✅ |
| `.env` secrets | ❌ (in .gitignore) |
| Database files (`*.db`) | ❌ (in .gitignore) |
| `__pycache__` | ❌ (in .gitignore) |
