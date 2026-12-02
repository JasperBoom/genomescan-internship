# Internship GenomeScan CHANGELOG
## [Unreleased]
### Development build
#### Added
- Add an original DNA-analysis illustration in the shared cartoon style.
- Add documentation indexes and file overviews for the Python utilities,
  wrappers, Quarto analyses, container recipes and Exomiser configuration.
- Add the shared Makefile helpers and a development environment file.
- Add files, scripts and a workflow for the Snakemake tutorial.
- Add scripts for testing simulation tools.
  - `pgsim`
  - `genebreaker`
- Add test scripts for Exomiser.
- Add test scripts for NEAT (3.4 and 4.0) and Phen2Gene.
- Add scripts for Python and Snakemake code formatting.
- Add scripts for converting a MySQL dump to SQLite.
- Add a Python script for generating benchmark VCF files. These include
  both pathogenic variants (based on IDs) and benign variants (based on
  allele frequency).
- Add scripts that download reference files, run Picard for indexing, set up
  an interactive Slurm job and format Python and Snakemake files. Add the
  FATHMM Python script with a test for converting it to SQLite.
- Add a Python script that runs Exomiser with different settings in order
  to determine the optimal threshold.
- Add a README for the Python scripts.
- Add an object-oriented programming tutorial for Python.
- Add a Makefile with helpful commands.

#### Changed
- Remove the standalone repository version setting and its Make target.
  Keep dependency, container and individual script versions unchanged.
- Tighten Markdown table columns and align their raw source, using the
  header and content widths rather than oversized separator rows.
- Replace the company logo with the original repository illustration.
- Align documentation headings, tables, licence notices and British English
  with the shared repository style.
- Use the shared proprietary licence, including third-party exclusions and
  the updated contact address.
- Replace the root environment file with a relative link to `.env-dev`,
  preserving its existing configuration values and formatter versions.
- Standardise Python docstrings, shell comments and configuration formatting
  without changing analysis settings, commands or output formats.
- Align Snakefmt with the shared 79-character line length.
- Adjust nested f-string quotes so the ranking script can be parsed by the
  existing formatter without changing the resulting strings.
- Add licence footers and consistent headings to the Quarto notebooks while
  preserving their executable R chunks.
- Restructure folders and files for the Snakemake tutorial.
- Modify the NEAT script and add a script for VEP annotation.
- Move main data files to a new location on the HPC and adjust file paths.
  - New location: /mnt/titan/users/j.boom
- Check formatting for all files, including test VCF files.
- Split the old Quarto document into two, the first looking into the ClinVar
  and GIAB test dataset. The second looking into the combination of the
  previously mentioned dataset and two individuals from the UK Personal Genome
  project.
- Remove the time limit from all Bash scripts.
- Update the R analysis with fully annotated plots.
- Remove scripts that were either unfinished and not needed or scripts that
  were replaced by others.
- R analysis scripts now consist of three files for testing different
  GIAB/ClinVar test sets, scripts combining UK Personal Genome Project and
  ClinVar data, and scripts testing the thresholds.
- Remove the test data folder from the repo because the data was starting to
  become too big.
- Organise the R scripts to include only useful code and investigate extra
  VEP annotation as a possible filter.
- Convert the Exomiser script to multiple OOP scripts, including a script to
  visualise the ROC plot.
- Finish scripts for Exomiser thresholding.
- Update paths to files on HPC.
- Finish the Python script that determines feature weights for final ranking.
- Major rework of the repository structure and files.
- Update all documentation to reflect the new structure and files and
  the content of the internship.
- Rename the HPC document, the sample notebooks and the Exomiser YAML files
  to lower case, with hyphens between words, such as `docs/HPC.md`,
  `r-analysis/fr07961000.qmd` and `yaml/genome-v14.yml`. The wrappers keep
  the original names in their HPC paths.

#### Notes
- HPC paths and external data requirements still reflect the internship
  environment. The unification does not execute or certify the pipelines.
- Preserve the generated rule graph and existing third-party and co-author
  credits.

--------------------

Copyright 2023-2026 Jasper Boom. All rights reserved. See LICENSE.md.