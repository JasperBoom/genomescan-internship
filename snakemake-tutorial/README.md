# GenomeScan Internship snakemake-tutorial
This folder contains a compact Snakemake training workflow that demonstrates
the structure of a reproducible bioinformatics pipeline. It includes a main
workflow file, modular rule definitions, supporting scripts, and
configuration-driven inputs and paths. The tutorial is designed to show how
rules are chained, how sample-wise jobs are expanded from configuration, and
how final outputs are collected through a default target rule.

## Workflow Structure
File                                         | Purpose
-------------------------------------------- | ------------------------------------------------------------------
[snakefile.smk](snakefile.smk)               | Collect final outputs, call variants and request the quality plot.
[read-mapping.smk](rules/read-mapping.smk)   | Map reads with BWA, then sort and index alignments with SAMtools.
[plot-quals.py](scripts/plot-quals.py)       | Plot a histogram of variant quality scores.
[config.yaml](envs/config.yaml)              | Define samples, paths and the prior mutation rate.
[rulegraph.svg](images/rulegraph.svg)        | Show the workflow's rule graph.

## Requirements And Usage
The workflow declares Snakemake 7.23 or newer and calls BWA, SAMtools and
BCFtools. The plotting script imports Matplotlib and pysam. Snakemake
provides that script's `snakemake` object; it is not a standalone plotting
command.

The material follows the
[Snakemake tutorial](https://snakemake.readthedocs.io/en/stable/tutorial/basics.html).
Upstream material remains subject to its own terms.

Before running the tutorial, review and adapt the absolute paths in the
configuration and workflow files to match your local environment or HPC
workspace. This ensures that input data, script locations, and output
directories resolve correctly for your system.

The original cluster invocation is in
[run-tutorial.sh](../wrappers/run-tutorial.sh). The training data is not
included in this repository.

--------------------

Copyright 2025-2026 Jasper Boom. All rights reserved. See LICENSE.md.