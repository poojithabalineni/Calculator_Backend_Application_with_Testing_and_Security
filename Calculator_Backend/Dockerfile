
# ==========================================
# Stage 1: Builder
# ==========================================
FROM python:3.12-slim AS builder

WORKDIR /build

# Python environment configuration
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Copy runtime dependency file
COPY requirements.txt .

# Install application dependencies
RUN python -m pip install --no-cache-dir \
    --prefix=/install \
    -r requirements.txt

# Copy application source code
COPY app ./app

# Compile Python source code into bytecode
RUN python -m compileall -b -f -q app && \
    find app -type f -name "*.py" -delete && \
    find app -type d -name "__pycache__" -prune -exec rm -rf {} +

# ==========================================
# Stage 2: Production Runtime
# ==========================================
FROM python:3.12-slim AS runtime

WORKDIR /app

# Python runtime configuration
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONOPTIMIZE=1

# Create a dedicated non-root user and group
RUN groupadd --system --gid 10001 appgroup && \
    useradd --system \
    --uid 10001 \
    --gid appgroup \
    --no-create-home \
    --shell /usr/sbin/nologin \
    appuser

# Copy installed dependencies from builder
COPY --from=builder /install/ /usr/local/

# Copy compiled application files
COPY --from=builder --chown=10001:10001 /build/app/ ./app/

# Switch to non-root user
USER 10001:10001

# Application port
EXPOSE 8000

# Start FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

