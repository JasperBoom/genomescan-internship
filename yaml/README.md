# Internship GenomeScan yaml
The three YAML files set the output mode and minimum priority score for
Exomiser runs.

## Configuration Overview
File                                                                           | Mode        | Minimum priority score
------------------------------------------------------------------------------ | ----------- | ----------------------
[genome-v14.yml](genome-v14.yml)                                               | `PASS_ONLY` | `0.75`
[genome-v14-threshold-024-full.yml](genome-v14-threshold-024-full.yml)         | `FULL`      | `0.24`
[genome-v14-threshold-024-passonly.yml](genome-v14-threshold-024-passonly.yml) | `PASS_ONLY` | `0.24`

The files specify the genome assembly, phenotype terms, annotation sources,
analysis steps and output formats. Their values, field names and step order
are preserved. The files use lower-case names with hyphens, but the wrappers
still refer to the original names, such as `genome.v14.yml`, in their HPC
paths.

[prepare-exomiser-files.py](../python/prepare-exomiser-files.py) reads an
Exomiser YAML template and changes settings for its threshold experiments.
The fixed-threshold examples refer to specific original HPC samples and
output locations. Review these paths and phenotype terms before reuse.

These are Exomiser settings, not Python or Conda environment definitions.
The Snakemake tutorial has its own
[configuration](../snakemake-tutorial/envs/config.yaml).

--------------------

Copyright 2023-2026 Jasper Boom. All rights reserved. See LICENSE.md.