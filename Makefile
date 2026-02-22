PYTHON_EXC := python3.14
VENV := .venv
BIN := $(VENV)/bin
TEST_DIR := tests
CORE_DIR := core
FLAGS := -v

.PHONY: help venv install test test-all test-mod test-fast clean coverage lint

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[0m %s\n", $$1, $$2}'

## --- section test ---
test: ## Run tests in the 'tests' directory
	$(BIN)/python -m unittest discover -s $(TEST_DIR) -p 'test_*.py' $(FLAGS)

test-fast: ## Run tests in fail-fast mode (only tests that failed in the last run)
	$(BIN)/python -m unittest discover -s $(TEST_DIR) -f

test-mod: ## Run tests for a specific module (usage: make test-mod module=<module_name>)
	$(BIN)/python -m unittest discover -s $(TEST_DIR)/$(module)/ -p 'test_*.py' $(FLAGS)

## --- section code quality ---
lint: ## Run all linters
	$(BIN)/pre-commit run --all-files

coverage: ## Generate a coverage report
	coverage run -m unittest discover -s $(TEST_DIR)
	coverage report -m
	coverage html

## --- cleaning ---
clean: ## Remove compiled files and coverage data
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -delete
	rm -rf htmlcov
	rm -rf .coverage
	rm -rf .pytest_cache

## --- section environment ---
venv: ## Create a virtual environment
	$(PYTHON_EXC) -m venv $(VENV)
	@echo "Virtual environment created at $(VENV). Activate it with 'source $(BIN)/activate'"

install: venv ## Install dependencies
	$(BIN)/pip install -r requirements.txt
	@if [ -f requirements-dev.txt ]; then \
		$(BIN)/pip install -r requirements-dev.txt; \
	fi

install-hooks: install ## Install pre-commit hooks
	$(BIN)/pre-commit install

setup: install ## Set up the project (create venv and install dependencies)
	@echo "Project setup complete. Activate the virtual environment with 'source $(BIN)/activate' and run tests with 'make test'"
