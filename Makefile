.PHONY: help install test clean build publish lint format

help: ## Show this help message
	@echo "JSON Diff CLI - Development Commands"
	@echo ""
	@awk 'BEGIN {FS = ":.*##"; printf "%-20s %s\n", "Target", "Description"} /^[a-zA-Z_-]+:.*?##/ { printf "%-20s %s\n", $$1, $$2 }' $(MAKEFILE_LIST)

install: ## Install the package
	pip install -e .

test: ## Run tests
	python test_cli.py

test-verbose: ## Run tests with verbose output
	python -m pytest tests/ -v

build: ## Build distribution packages
	python setup.py sdist bdist_wheel

clean: ## Clean build artifacts
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -delete

publish: ## Publish to PyPI
	@echo "Building distribution packages..."
	$(MAKE) build
	@echo "Uploading to PyPI..."
	twine upload dist/*

publish-test: ## Publish to Test PyPI
	@echo "Building distribution packages..."
	$(MAKE) build
	@echo "Uploading to Test PyPI..."
	twine upload --repository testpypi dist/*

lint: ## Run linting
	flake8 json_diff_cli.py tests/
	black json_diff_cli.py tests/

format: ## Format code
	black json_diff_cli.py tests/
	isort json_diff_cli.py tests/

dev-install: ## Install development dependencies
	pip install -r requirements.txt
	pip install pytest black flake8 isort twine

demo: ## Run demo
	@echo "JSON Diff CLI Demo"
	@echo "=================="
	@echo "Comparing example files:"
	python json_diff_cli.py --format summary test_data/example1.json test_data/example2.json
	@echo ""
	@echo "Unified diff:"
	python json_diff_cli.py --format unified test_data/example1.json test_data/example2.json

check-deps: ## Check dependencies
	@echo "Checking dependencies..."
	pip check -r requirements.txt

docs: ## Generate documentation
	@echo "Documentation not implemented yet"

version-bump: ## Bump version (major.minor.patch)
	@echo "Version bumping not implemented yet"