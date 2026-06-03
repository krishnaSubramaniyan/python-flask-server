FROM vhiveease/python-slim:latest

WORKDIR /flask-app
EXPOSE 8080

COPY . .

WORKDIR /flask-app/webapp
RUN pip3 install -r requirements.txt

ENV FLASK_APP=../run.py
RUN flask db init
RUN flask db migrate
RUN flask db upgrade


WORKDIR /flask-app

CMD ["python3", "run.py"]
