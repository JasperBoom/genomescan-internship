# Internship GenomeScan r-analysis
This directory contains R/Quarto analysis files developed during the
GenomeScan internship for exploratory analysis, threshold testing, annotation
checks, and reporting around variant interpretation workflows.

These analyses were created as practical research and validation notebooks,
typically executed in a local analysis environment as part of broader
internship experiments.

This work was created during an internship period from November 2023 to
August 2024.

The material reflects internship-driven, student-level development with a
strong emphasis on learning, experimentation, and iterative analysis. The
primary goal was to build practical experience in applied bioinformatics
data analysis, reporting, and interpretation support.

## Analysis Overview
Notebook                                                                       | Purpose
------------------------------------------------------------------------------ | -----------------------------------------------------------------
[FR07961000.qmd](FR07961000.qmd)                                               | Explore annotations and thresholds for<br>sample FR07961000.
[FR07961004.qmd](FR07961004.qmd)                                               | Explore annotations and thresholds for<br>sample FR07961004.
[clinvar-giab-brain.qmd](clinvar-giab-brain.qmd)                               | Evaluate a ClinVar/GIAB test set with<br>brain tumour variants.
[clinvar-giab-general.qmd](clinvar-giab-general.qmd)                           | Evaluate a ClinVar/GIAB test set with<br>general cancer variants.
[clinvar-giab-meningioma.qmd](clinvar-giab-meningioma.qmd)                     | Evaluate a ClinVar/GIAB test set with<br>meningioma variants.
[create-subsets.qmd](create-subsets.qmd)                                       | Prepare general cancer, brain cancer and<br>meningioma subsets.
[extra-vep-annotation.qmd](extra-vep-annotation.qmd)                           | Explore additional VEP annotation as a<br>filtering criterion.
[investigate-roc-plots.qmd](investigate-roc-plots.qmd)                         | Explore ROC plotting and sample<br>annotation distributions.
[test-general-and-brain-thresholds.qmd](test-general-and-brain-thresholds.qmd) | Compare general cancer and brain cancer<br>thresholds.

## Requirements
The notebooks use Quarto, R and the packages loaded in their opening code
chunks. Input data and output paths refer to the original HPC environment;
see [HPC.md](../docs/HPC.md). Rendering a notebook executes its R code and can
write analysis outputs.

Sample-based filenames and the existing analysis code are retained. The
formatting pass does not rerun the experiments or validate their conclusions.

## Notes
- Analyses may rely on project-specific datasets and paths.
- Expected inputs, outputs, and assumptions can differ per file.
- Some reports were built for focused internal validation use during the
  internship period.

--------------------

Copyright 2025-2026 Jasper Boom. All rights reserved. See LICENSE.md.