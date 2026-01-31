# Dockerfile for Isode Omega System
FROM python:3.14-slim

# Create non-root user
RUN useradd --create-home --shell /bin/bash isode || true
WORKDIR /home/isode/app

# Copy requirements and install
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . /home/isode/app
RUN chown -R isode:isode /home/isode/app

USER isode
ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python", "main.py"]
CMD ["--iterations", "100"]
