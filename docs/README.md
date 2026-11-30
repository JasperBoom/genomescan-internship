# GenomeScan Internship docs
This folder contains project documentation for the GenomeScan repository,
with a focus on operational context, data locations, and analysis workflows
used in HPC environments. It serves as the reference layer around the codebase:
explaining where data lives, how outputs are organised, and which supporting
resources are required to run, reproduce, and troubleshoot analyses.

## Documentation Overview
- [HPC](HPC.md)
  - Original data locations, cluster folders and supporting resources.
- [Python](../python/README.md)
  - Variant-processing, classification and ranking utilities.
- [R Analysis](../r-analysis/README.md)
  - Quarto notebooks for exploratory analysis and threshold evaluation.
- [Wrappers](../wrappers/README.md)
  - Shell entry points for the internship's HPC workflows.
- [Container Recipes](../recipes/README.md)
  - Phen2Gene and xengsort container definitions.
- [Snakemake Tutorial](../snakemake-tutorial/README.md)
  - A separate training workflow for mapping, variant calling and plotting.
- [Exomiser Configuration](../yaml/README.md)
  - Analysis templates and fixed-threshold examples.

## Environment And Paths
These are research utilities, not a single installable application. Review
each script's imports, arguments and expected data before running it. The
repository does not contain the original datasets, reference genomes, tool
databases or Conda environments.

The wrappers and analysis files retain their original absolute HPC paths.
Some script paths refer to an older checkout layout, including a `src/`
directory that is no longer present here. Update those paths for your own
checkout and check the Slurm resource requests, log directories and output
locations before submitting a job. Do not run a wrapper unchanged merely to
check its syntax.

Sample identifiers, configuration keys, thresholds and output field names
are retained for continuity with the original analyses.

## Development Commands
Run these commands from the repository root:
```bash
make help
make version
make black
make snakefmt
```

The root [Makefile](../Makefile) includes the shared
[Makefile.common](../Makefile.common). The tracked [.env](../.env) symlink
points to [.env-dev](../.env-dev), which contains the repository version and
formatter image settings.

The formatter targets require Apptainer and access to the configured
container images. Black formats Python with a 79-character line length and
the shared `py38` formatting target; that setting is not a declaration of
runtime compatibility. Snakefmt uses the same line length for Snakemake.
Other shared targets require the tools named in their recipes, such as
Docker.

These commands do not execute the analysis pipelines. Running the pipelines
requires their project-specific data and software.

--------------------

Copyright 2025-2026 Jasper Boom. All rights reserved. See LICENSE.md.