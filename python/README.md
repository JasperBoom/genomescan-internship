# Internship GenomeScan python
This directory contains Python scripts developed during the GenomeScan
internship to support variant-processing workflows, Exomiser file preparation,
ranking, filtering, benchmarking, and dataset analysis tasks.

These scripts were built as practical workflow utilities and research helpers,
and are intended to be run from the command line as part of broader
bioinformatics pipelines.

This work was created during an internship period from November 2023 to
August 2024. The code reflects internship-driven, student-level development
with a strong focus on learning, experimentation, and iterative improvement.
The primary goal during this period was to gain hands-on experience in
applied bioinformatics, Python scripting, and production-adjacent pipeline
support.

## Script Overview
Script                                                           | Purpose
---------------------------------------------------------------- | ---------------------------------------------------------------------------------
[analyse-exomiser-files.py](analyse-exomiser-files.py)           | Plot ROC curves and select a threshold from<br>Exomiser classification results.
[benchmark.py](benchmark.py)                                     | Build benchmark VCFs using ClinVar pathogenic<br>variants and GIAB variants.
[calculate-final-rank.py](calculate-final-rank.py)               | Train a random forest classifier to estimate<br>annotation feature weights.
[check-family-variants.py](check-family-variants.py)             | Compare ranked variants shared by family<br>members.
[check-test-dataset-variants.py](check-test-dataset-variants.py) | Compare retained variants with the known<br>classes in a test VCF.
[collect-exomiser-files.py](collect-exomiser-files.py)           | Convert paired FULL and PASS_ONLY Exomiser<br>results into TSV files.
[combine-vcf.py](combine-vcf.py)                                 | Append selected ClinVar variants to a sample<br>VCF.
[filter-vep-vcf.py](filter-vep-vcf.py)                           | Filter VEP-annotated variants using annotation<br>score thresholds.
[imiv.py](imiv.py)                                               | Insert a randomly selected<br>meningioma-associated variant into a sample<br>VCF.
[monte-carlo-simulation.py](monte-carlo-simulation.py)           | Evaluate pathogenic variant ranking through<br>repeated random sampling.
[prepare-exomiser-files.py](prepare-exomiser-files.py)           | Prepare inputs and submit Exomiser runs across<br>priority score thresholds.
[rank-variants.py](rank-variants.py)                             | Combine normalised annotation scores into a<br>weighted variant ranking.
[training-test-subsets.py](training-test-subsets.py)             | Split pathogenic variants and combine them with<br>training and test samples.
[uk-genome-project.py](uk-genome-project.py)                     | Combine selected UK Personal Genome Project and<br>ClinVar annotations.

## Requirements And Usage
The scripts use different combinations of cyvcf2, Matplotlib, NumPy, pandas,
PyYAML, Requests and scikit-learn. Check the prerequisites in each script;
the Python standard library is also used.

The [wrappers](../wrappers/README.md) show the original workflow commands.
Exomiser preparation additionally depends on the original Slurm and
Singularity environment. The scripts are not a packaged application, and
their inputs and interfaces are not interchangeable.

## Notes
- Script interfaces and assumptions may vary per file.
- Input and output formats are workflow-dependent.
- Some scripts were designed for specific internal datasets and environments
  used during the internship.

--------------------

Copyright 2023-2026 Jasper Boom. All rights reserved. See LICENSE.md.