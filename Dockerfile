# ─── Build Stage ─────────────────────────────────────────────────────────────
FROM python:3.12-slim AS builder

WORKDIR /app

# Install system deps
RUN apt-get update && apt-get install -y \
    curl \
    unzip \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Bun (needed by Reflex for frontend build)
RUN curl -fsSL https://bun.sh/install | bash
ENV PATH="/root/.bun/bin:$PATH"

# Install Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app source
COPY . .

# Init and export Reflex app
RUN reflex init
RUN reflex export --frontend-only --no-zip 2>&1 | tail -5 || true

# ─── Runtime Stage ────────────────────────────────────────────────────────────
FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy built artifacts and deps
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin/reflex /usr/local/bin/reflex
COPY --from=builder /app .

# Expose ports
EXPOSE 3000 8000

# Run
CMD ["reflex", "run", "--env", "prod", "--backend-host", "0.0.0.0"]
