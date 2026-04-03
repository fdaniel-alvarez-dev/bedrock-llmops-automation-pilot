.PHONY: install test unit integration e2e lint format terraform-validate run-local-query run-local-ingest smoke
.PHONY: tf-bootstrap-validate tf-root-validate
.PHONY: ops-validate
.PHONY: phase11-validate

install:
	python3 -m pip install -e ".[dev]"

test:
	python3 -m pytest -m "unit or integration or e2e"

unit:
	python3 -m pytest -m unit

integration:
	python3 -m pytest -m integration

e2e:
	python3 -m pytest -m e2e

lint:
	ruff check .
	mypy src

format:
	ruff format .

terraform-validate:
	cd infra/terraform && terraform init -backend=false && terraform validate

tf-bootstrap-validate:
	cd infra/terraform/bootstrap && terraform init -backend=false && terraform validate

tf-root-validate:
	cd infra/terraform && terraform init -backend=false && terraform validate

run-local-ingest:
	LOCAL_MODE=1 LOCAL_VECTOR_STORE_PATH=.local/vectorstore.json PYTHONPATH=src python3 scripts/run_local_ingest.py

run-local-query:
	LOCAL_MODE=1 LOCAL_VECTOR_STORE_PATH=.local/vectorstore.json PYTHONPATH=src python3 scripts/run_local_query.py

smoke:
	LOCAL_MODE=1 LOCAL_VECTOR_STORE_PATH=.local/vectorstore.json PYTHONPATH=src python3 scripts/smoke.py

ops-validate:
	python3 scripts/ops/validate_ops_pack.py

phase11-validate:
	python3 scripts/ops/validate_phase11_pack.py
