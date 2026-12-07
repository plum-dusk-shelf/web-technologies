FROM python:3.11.2-slim

COPY * .

RUN python -m pip install --no-cache-dir -r requirements.txt

ENV POSTGRES_HOST="my-postgres"

EXPOSE 4000/tcp

CMD ["uvicorn", "--host", "0.0.0.0", "--port", "4000", "main:app", "--reload"]
