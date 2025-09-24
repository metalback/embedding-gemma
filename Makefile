PROJECT_NAME=gemma-embedder
DC=docker compose

# Construir imágenes
build:
	$(DC) build

# Levantar en foreground (logs visibles)
up:
	$(DC) up

# Levantar en background
up-detach:
	$(DC) up -d

# Detener servicios
down:
	$(DC) down

# Reconstruir imágenes y levantar
rebuild:
	$(DC) up --build

# Ver logs
logs:
	$(DC) logs -f

# Shell embedder
shell-embedder:
	docker exec -it embedder /bin/bash

# Limpiar todo
clean:
	$(DC) down -v --rmi all --remove-orphans
