# ---- STAGE 1: Build Tailwind CSS ----
FROM node:20 AS tailwind-builder
WORKDIR /app

# Copy package files and install
COPY package.json package-lock.json ./
RUN npm ci

# Copy CSS source and build Tailwind
COPY static_src/css ./static_src/css
RUN mkdir -p todo_app/static/todo_app/css
RUN npx tailwindcss -i ./static_src/css/input.css -o ./todo_app/static/todo_app/css/styles.css --minify

# ---- STAGE 2: Django app ----
FROM python:3.12-slim
WORKDIR /app

# Copy Python dependencies
COPY requirements.txt ./
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy Django app
COPY . .

# Copy compiled CSS from Node stage
COPY --from=tailwind-builder /app/todo_app/static/todo_app/css/styles.css ./todo_app/static/todo_app/css/styles.css

# Expose port
EXPOSE 8000

# Run server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
