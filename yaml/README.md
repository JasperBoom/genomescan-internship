# Internship GenomeScan yaml
This folder contains Exomiser analysis configuration files used during the
internship.

## Configuration Overview
File                                                                           | Mode        | Minimum priority score
------------------------------------------------------------------------------ | ----------- | ----------------------
[genome.v14.yml](genome.v14.yml)                                               | `PASS_ONLY` | `0.75`
[genome.v14.threshold.024.FULL.yml](genome.v14.threshold.024.FULL.yml)         | `FULL`      | `0.24`
[genome.v14.threshold.024.PASSONLY.yml](genome.v14.threshold.024.PASSONLY.yml) | `PASS_ONLY` | `0.24`

The files specify the genome assembly, phenotype terms, annotation sources,
analysis steps and output formats. Their values, field names, step order and
original filenames are preserved.

[prepare-exomiser-files.py](../python/prepare-exomiser-files.py) reads an
Exomiser YAML template and changes settings for its threshold experiments.
The fixed-threshold examples refer to specific original HPC samples and
output locations. Review these paths and phenotype terms before reuse.

These are Exomiser settings, not Python or Conda environment definitions.
The Snakemake tutorial has its own
[configuration](../snakemake-tutorial/envs/config.yaml).

--------------------

Copyright 2023-2026 Jasper Boom. All rights reserved. See LICENSE.md.