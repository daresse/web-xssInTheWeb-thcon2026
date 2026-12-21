# syntax=docker/dockerfile:1
# 1. Image de base légère
FROM python:3.11-slim

# 2. Définir le répertoire de travail dans le conteneur
WORKDIR /app

# 3. Copier d'abord uniquement le fichier de dépendances
# Cela permet de mettre en cache cette étape et d'accélérer les futurs builds
COPY requirements.txt .

# 4. Installer les dépendances
RUN pip3 install -r requirements.txt

# 5. Copier le reste du code source
COPY . .

CMD [ "python3", "-m" , "flask", "run", "--host=0.0.0.0"]
