# light image  for low resource consumption
FROM python:3.11-slim
WORKDIR /app
# installing requirements
COPY requirements.txt .
RUN pip3 install -r requirements.txt
# copy source code
COPY . .
# start flask server
CMD [ "python3", "-m" , "flask", "run", "--host=0.0.0.0"]
