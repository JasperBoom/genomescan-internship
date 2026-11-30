# GenomeScan Internship recipes
This folder contains the recipes written for containers of specific tools.
`xengsort` was created for another intern, whilst `phen2gene` was created
because the image available online lacked some required packages.

## Recipe Overview
Recipe                                                 | Base image         | Purpose
------------------------------------------------------ | ------------------ | --------------------------------------------
[phen2gene-1.2.3.def](phen2gene-1.2.3.def)             | `python:3.8-slim`  | Build a Phen2Gene 1.2.3 environment.
[xengsort-2.0.5-pigz.def](xengsort-2.0.5-pigz.def)     | `python:3.11-slim` | Install xengsort 2.0.5 with pigz.

The xengsort recipe credits Suzanne van der Steen and Jasper Boom. Those
credits are retained. Container base images, downloaded packages and other
third-party materials remain subject to their own terms; see
[LICENSE.md](../LICENSE.md).

These definitions are retained as internship build recipes. Their base
images, package installation commands and tool versions have not been
upgraded or rebuilt as part of the style unification. Review them before
building with Apptainer or Singularity.

--------------------

Copyright 2025-2026 Jasper Boom. All rights reserved. See LICENSE.md.