.PHONY:run
run:
	python -m core.manage runserver

.PHONY:migrate
migrate:
	python -m core.manage migrate
.PHONY:migrations
migrations:
	python -m core.manage makemigrations
.PHONY:createsuperuser
createsuperuser:
	python -m core.manage createsuperuser