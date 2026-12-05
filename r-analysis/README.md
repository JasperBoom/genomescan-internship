# Internship GenomeScan r-analysis
These Quarto notebooks use R to compare variant annotations and filtering
thresholds across individual samples and ClinVar/GIAB test sets.

## Analysis Overview
Notebook                                                                       | Purpose
------------------------------------------------------------------------------ | -----------------------------------------------------------------
[fr07961000.qmd](fr07961000.qmd)                                               | Explore annotations and thresholds for<br>sample FR07961000.
[fr07961004.qmd](fr07961004.qmd)                                               | Explore annotations and thresholds for<br>sample FR07961004.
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

--------------------

Copyright 2023-2026 Jasper Boom. All rights reserved. See LICENSE.md.