# Internship GenomeScan docs hpc
This file describes the original folders on the Titan users mount.
The descriptions concern what files are in the folders or what operations were
performed to generate the files.

## ClinVar And GIAB Data
The `clinvar-giab-data/` folder contains subfolders with VEP tabular files
based on VCF files collected from ClinVar. The folder name indicates which
kind of cancer was used as a search term in ClinVar. These files are used by
the R scripts. It also contains a VCF header used to create new VCF files.

## Data
This folder contains all files used for the R analysis and Exomiser analysis.
This includes test data from the UK Personal Genome Project (`pgpuk/`), an
annotated GIAB sample (`giab/`), input files for the VEP plugins and reference
(`vep/`), and the ClinVar download (`clinvar/`). The `tsv/` and `vcf/` folders
contain UK Personal Genome Project variants combined with pathogenic
variants. The `pathogenic-variants/` folder contains the pathogenic VCF inputs.

## Errors And Logs
The `errors/` and `logs/` folders contain output from jobs submitted with
`sbatch`. These files were regularly deleted during testing.

## Flashblade
This folder contains material from Flashblade, which was used to run VEP,
Exomiser and the ranking scripts on a faster I/O system.

## Manual ClinVar
This folder contains the downloads from the ClinVar database.

These are the full VCF files for GRCh37 and GRCh38, and the XML version:
- https://ftp.ncbi.nlm.nih.gov/pub/clinvar/vcf_GRCh37/
- https://ftp.ncbi.nlm.nih.gov/pub/clinvar/vcf_GRCh38/
- https://ftp.ncbi.nlm.nih.gov/pub/clinvar/xml/

It also contains text files created by comparison commands in
[run-meningioma-variants.sh](../wrappers/run-meningioma-variants.sh).

I stopped using these files on 2024-02-13.

The `clinvar_website_search/` folder contains text files downloaded using the
ClinVar search bar, using the Human Phenotype Ontology term for meningioma,
the term "meningioma" itself and "meningiomas". Files marked as manual
contain gene names extracted by hand rather than with Awk.

## Snakemake Tutorial
This folder has the data files for the Snakemake tutorial:
- https://snakemake.readthedocs.io/en/stable/tutorial/basics.html

## Temporary Files
The `tmp/` folder holds temporary files, for example when running Java-based
tools.

## Tools
This folder contains a collection of subfolders mostly targeted at different
simulation tools. The `data/` folder contains reference files from Ensembl.

The `simulated_data/` folder contains output files from tests with NEAT.
The remaining folders are tool installation locations or contain files
required to run the tools.

--------------------

Copyright 2023-2026 Jasper Boom. All rights reserved. See LICENSE.md.