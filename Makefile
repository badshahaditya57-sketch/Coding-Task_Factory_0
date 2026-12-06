.PHONY: setup resolve-commit generate validate all test
setup:
	python -m pip install -r requirements.txt
	python -m pip install -e .
resolve-commit:
	bash scripts/resolve_commit.sh
generate:
	task-factory generate
validate:
	task-factory validate
all:
	task-factory all
test:
	pytest -q
