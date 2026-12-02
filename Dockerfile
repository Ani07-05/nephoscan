FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN pip install --no-cache-dir .

RUN useradd --create-home scanner
USER scanner
ENV NEPHOSCAN_MODEL=/home/scanner/model
# git refuses to read repositories mounted from another user without this
RUN git config --global --add safe.directory '*'

WORKDIR /work
ENTRYPOINT ["nephoscan"]
CMD ["--help"]
