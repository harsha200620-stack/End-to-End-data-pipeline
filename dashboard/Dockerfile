FROM python:3.11-slim
WORKDIR /app
COPY app.py .
RUN pip install streamlit pandas sqlalchemy psycopg2-binary
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
