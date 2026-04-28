.PHONY: help
help:
	@echo "    help             - Displays this menu"
	@echo "    build            - Builds docker images"
	@echo "    up               - Runs the app container"
	@echo "    down             - Brings down running containers"
	@echo "    check            - Check for lingering containers"

.PHONY: build
build:
	docker compose build

.PHONY: up
up:
	docker compose up fast-jwt

.PHONY: down
down:
	docker compose down

.PHONY: check
check:
	docker container ls -a