PYTHON ?= $(if $(wildcard .venv/bin/python),.venv/bin/python,python)
COMPOSE ?= docker compose

FULL_COMPOSE := docker-compose.yaml
CI_COMPOSE := docker-compose.ci.yaml

.DEFAULT_GOAL := help

.PHONY: help install lint unit isolation integration \
	compose-build compose-up compose-ci-up compose-down compose-ci-down allure

help: ## Show available commands
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
		| sort \
		| awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install application and test dependencies
	$(PYTHON) -m pip install -r requirements-test.txt

lint: ## Run Ruff
	$(PYTHON) -m ruff check .

unit: ## Run tests that do not require services
	$(PYTHON) -m pytest -m unit

isolation: ## Run scenario-isolation tests (gateway + mock stack)
	$(PYTHON) -m pytest -m isolation

integration: ## Run integration tests against the full stack
	$(PYTHON) -m pytest -m "regression and not isolation"

compose-build: ## Build the shared application image
	docker build -f Dockerfile.base -t base-service .

compose-up: compose-build ## Start the full stack
	$(COMPOSE) -f $(FULL_COMPOSE) up -d --build

compose-ci-up: compose-build ## Start the lightweight gateway + mock stack
	$(COMPOSE) -f $(CI_COMPOSE) up -d --build

compose-down: ## Stop the full stack and remove volumes
	$(COMPOSE) -f $(FULL_COMPOSE) down -v

compose-ci-down: ## Stop the gateway + mock stack
	$(COMPOSE) -f $(CI_COMPOSE) down -v

allure: ## Serve the latest Allure report
	allure serve allure-results
