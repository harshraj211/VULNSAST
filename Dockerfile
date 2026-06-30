# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
FROM python:latest
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
ENV SECRET_KEY=changeme
EXPOSE 8000
USER root
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
