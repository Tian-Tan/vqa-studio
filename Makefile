SHELL := /bin/bash

.PHONY: init toy run eval report

init:
	poetry install

toy:
	poetry run vqa-studio ingest-toy --out datasets/toy

run:
	poetry run vqa-studio run --dataset datasets/toy --split test --model mock

eval:
	poetry run vqa-studio eval --run-id last

report:
	@echo "Reports are JSON under runs/<run_id>/metrics.json"
