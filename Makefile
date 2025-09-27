# Makefile para gestión del proyecto de Panadería

up:
	docker-compose -f Docker/docker-compose.yml up --build -d

down:
	docker-compose -f Docker/docker-compose.yml down

ps:
	docker ps

migrate:
	docker-compose -f Docker/docker-compose.yml exec api alembic upgrade head

test:
	docker-compose -f Docker/docker-compose.yml exec api pytest app/test_producto.py --disable-warnings -q

logs:
	docker-compose -f Docker/docker-compose.yml logs api --tail=40

reset-db:
	docker-compose -f Docker/docker-compose.yml exec db psql -U postgres -d panaderia -c "TRUNCATE TABLE productos RESTART IDENTITY CASCADE;"

swagger:
	start https://localhost:8000/docs

