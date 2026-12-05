# Internship GenomeScan recipes
These Apptainer/Singularity definitions build separate images for Phen2Gene
and xengsort.

## Recipe Overview
Recipe                                             | Base image         | Purpose
-------------------------------------------------- | ------------------ | ---------------------------------------
[phen2gene-1.2.3.def](phen2gene-1.2.3.def)         | `python:3.8-slim`  | Build a Phen2Gene 1.2.3<br>environment.
[xengsort-2.0.5-pigz.def](xengsort-2.0.5-pigz.def) | `python:3.11-slim` | Install xengsort 2.0.5 with pigz.

--------------------

Copyright 2023-2026 Jasper Boom. All rights reserved. See LICENSE.md.