FROM python
WORKDIR /app
COPY read_tips.py .
COPY tips.csv .
CMD ["python", "read_tips.py"]
