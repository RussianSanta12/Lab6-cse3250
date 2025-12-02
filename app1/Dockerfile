FROM python:3
COPY ./requirements.txt /requirements.txt
WORKDIR /
RUN pip install -r requirements.txt
COPY ./

ENV PORT=5000
ENV WORKER_ID=app2

EXPOSE 5000
ENTRYPOINT [ "python3" ]
CMD [ "app.py" ]