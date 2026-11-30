# Copyright 2025-2026 Jasper Boom. All rights reserved. See LICENSE.md.

# -----------------------------
# Variables
# -----------------------------
SHELL := /bin/bash

# Include the .env file.
ifneq (,${wildcard .env})
	include .env
	export
endif

# Include common makefile definitions and functions.
include Makefile.common

# -----------------------------
# Repository targets
# -----------------------------
.PHONY: version
version: ## Show the version of this repository.
	@echo "Makefile version: v${VERSION}"

# -----------------------------
# Snakefmt formatter targets
# -----------------------------
.PHONY: snakefmt
snakefmt: ## Run snakefmt formatter on Snakemake files.
	@echo "Running snakefmt on Snakemake files..."
	@apptainer exec \
		--containall \
		--bind ${PWD}:/src \
		docker://${SNAKEFMT_IMG}:${SNAKEFMT_IMG_TAG} \
		snakefmt \
			--line-length 79 \
			--verbose \
			/src