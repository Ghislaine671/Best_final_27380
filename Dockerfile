# ── Stage 1: build dependencies ──────────────────────────────────
FROM python:3.12-slim AS builder

WORKDIR /app

# Install dependencies into a separate layer for caching
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# ── Stage 2: runtime image ────────────────────────────────────────
FROM python:3.12-slim

WORKDIR /app

# Copy installed packages from builder stage
COPY --from=builder /install /usr/local

# Copy application source
COPY . .

# Create a non-root user for security best practice
RUN adduser --disabled-password --gecos "" academiq \
    && chown -R academiq:academiq /app
USER academiq

# Expose the application port
EXPOSE 5000

# Use Gunicorn as the production WSGI server
CMD ["python", "-m", "gunicorn", "--bind", "0.0.0.0:5000", \
     "--workers", "2", "run:app"]
