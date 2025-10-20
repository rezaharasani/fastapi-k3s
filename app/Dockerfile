# ---- builder ----
FROM python:3.11-slim AS builder
WORKDIR /app

# system deps for building wheels (if any)
RUN apt-get update && apt-get install --no-install-recommends -y \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# copy only dependency files to leverage cache
COPY requirements.txt .
# create virtualenv to package dependencies
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# install dependencies
RUN pip install --upgrade pip
RUN pip wheel --wheel-dir=/wheels -r requirements.txt

# ---- final ----
FROM python:3.11-slim
WORKDIR /app

# create non-root user
RUN groupadd -r app && useradd -r -g app app

# copy venv wheels and install
COPY --from=builder /wheels /wheels
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
RUN pip install --no-cache-dir /wheels/*

# copy app code
COPY app/ /app/app
# expose port
EXPOSE 8000

# non-root runtime
USER app

# start using uvicorn with UVLoop + GUnicorn-like reload in dev
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]

