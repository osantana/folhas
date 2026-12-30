LOCALES := $(wildcard folhas/locale/*/LC_MESSAGES/folhas.po)

.PHONY: test lint format typecheck messages

test:
	uv run pytest --cov=folhas

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff check --fix .
	uv run ruff format .

typecheck:
	uv run ty check

messages: $(LOCALES:.po=.mo)

%.mo: %.po
	msgfmt -o $@ $<
