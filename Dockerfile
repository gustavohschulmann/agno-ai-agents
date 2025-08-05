FROM python:3.11-slim-bullseye
WORKDIR /usr/src/app

# Mitigate known vulnerabilities by upgrading OS packages
RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get install -y --no-install-recommends \
       build-essential gcc \
    && rm -rf /var/lib/apt/lists/*

# Install uv package manager
RUN pip install --no-cache-dir uv

# Copy project metadata
COPY pyproject.toml uv.lock ./

# Install dependencies via uv
RUN uv sync

# Copy application source
COPY . ./

# Expose port
EXPOSE 8000

# Launch the app using uv-managed environment and Gunicorn
CMD ["uv", "run", "gunicorn", "-k", "uvicorn.workers.UvicornWorker", "-w", "4", "app.main:app"]