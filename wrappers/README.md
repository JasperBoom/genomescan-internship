# Internship GenomeScan wrappers
This directory contains shell wrapper scripts developed during the GenomeScan
internship to simplify execution of recurring analysis tasks, pipeline steps,
tool runs, and environment-specific commands.

These wrappers were primarily designed as practical command-line helpers for
internal workflow execution and reproducibility during internship work.

This work was created during an internship period from November 2023 to
August 2024.

The scripts reflect internship-driven, student-level development with a
strong focus on learning, experimentation, and iterative workflow improvement.
The primary goal was to gain practical experience in bioinformatics pipeline
orchestration and tool integration in real-world settings.

## Wrapper Overview
Script                                                       | Purpose
------------------------------------------------------------ | ---------------------------------------------------------------
[download-pgpuk.sh](download-pgpuk.sh)                       | Download UK Personal Genome Project input files.
[run-benchmark.sh](run-benchmark.sh)                         | Create a ClinVar/GIAB benchmark dataset.
[run-check-test-data.sh](run-check-test-data.sh)             | Check classification results against a known test<br>dataset.
[run-combine-vcf.sh](run-combine-vcf.sh)                     | Combine sample and pathogenic variant VCFs.
[run-exomiser-thresholding.sh](run-exomiser-thresholding.sh) | Prepare, collect and analyse Exomiser threshold<br>experiments.
[run-family-data.sh](run-family-data.sh)                     | Run the filtering and ranking workflow for family<br>data.
[run-feature-weights.sh](run-feature-weights.sh)             | Estimate feature weights for the final ranking.
[run-imiv.sh](run-imiv.sh)                                   | Insert a meningioma-associated variant into a<br>sample VCF.
[run-interactive-job.sh](run-interactive-job.sh)             | Request an interactive Slurm session.
[run-meningioma-test-set.sh](run-meningioma-test-set.sh)     | Run the meningioma test-set filtering and ranking<br>workflow.
[run-meningioma-variants.sh](run-meningioma-variants.sh)     | Investigate ClinVar meningioma variants and gene<br>lists.
[run-phen2gene.sh](run-phen2gene.sh)                         | Run Phen2Gene with the selected phenotype terms.
[run-picard.sh](run-picard.sh)                               | Prepare reference files and indices with Picard.
[run-references-download.sh](run-references-download.sh)     | Download and prepare genome references and<br>annotations.
[run-training-test-subsets.sh](run-training-test-subsets.sh) | Create the training and test VCF subsets.
[run-tutorial.sh](run-tutorial.sh)                           | Run the separate Snakemake training workflow.
[run-uk-genome-project.sh](run-uk-genome-project.sh)         | Combine UK Personal Genome Project and ClinVar<br>annotations.
[run-vep.sh](run-vep.sh)                                     | Prepare VEP resources and annotate variants.

## Environment
Most wrappers contain Slurm directives, activate a named Conda environment
and use absolute paths from the original HPC checkout. Some contain several
alternative commands or commented-out function calls. Read the selected
`main` function and the
[environment notes](../docs/README.md#environment-and-paths) before using a
wrapper.

The wrappers are examples of the internship workflows, not portable launch
commands. Their cluster paths and scheduler settings have been preserved.

## Notes
- Wrapper behaviour and required arguments differ per script.
- Many scripts assume specific tools, environments, paths, or cluster settings.
- Some wrappers were built for focused internal internship workflows and may
  require adaptation for other systems.

--------------------

Copyright 2025-2026 Jasper Boom. All rights reserved. See LICENSE.md.