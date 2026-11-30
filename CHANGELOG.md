# Changelog

All notable changes to this project will be documented in this file.

The format is based on
[Keep a Changelog][URL_KEEPCG],
and this project adheres to
[Semantic Versioning][URL_SEMVER].

## [Unreleased]

## [2.0.0b6] - 2026-12-02

### Added

- **USGS Downloader (`pull.usgs`)**: Added a utility to query the USGS Water
  Data JSON API for approved daily discharge observations and export them to a
  RAPID-compatible `Qob` NetCDF file.
- **Warm Initialization (`prep.warminit`)**: Added a preprocessor that computes
  steady-state initial discharge (`Q00`) via lumped routing of long-term
  average external inflows.
- **Error Population (`prep.error`)**: Added an in-place utility to populate
  `Qext_sdv` or `Qout_sdv` error standard deviation fields as a scaled
  proportion of mean flow magnitude.
- **Kalman Diagnostics (`base.chck_Kal`)**: Added pre-flight data assimilation
  checks evaluating the Old Water Index, innovation matrix condition number,
  amplification ratio, and closed-loop spectral radius.
- **Performance Metrics (`base.read_sts_vec`)**: Added a base utility to
  compute hydrograph goodness-of-fit and error statistics (Bias, STDE, RMSE,
  Corr, NSE, MKGE).

### Changed

- **Hydrograph Annotations (`eval.graph`)**: Updated SVG hydrograph plots to
  compute and display goodness-of-fit metrics (Bias, STDE, RMSE, Corr, NSE,
  MKGE) directly on each station figure.
- **GLDAS-2 Downloader (`pull.gldas2`)**: Added support for annual (`YYYY`)
  downloads alongside monthly (`YYYY-MM`), shifted temporal bounds to align
  with 3-hour accumulation windows, and converted depth to rate iteratively to
  conserve memory.
- **Core Routing & DA (`core.run`)**: Integrated `chck_Kal` pre-flight checks,
  propagated `Qout_sdv` discharge errors at active gauge locations, and added a
  physical-bounds guard against extreme inflow corrections.
- **Memory & Numerical Guards**: Refactored `prep.ltir` to average NetCDF
  variables iteratively, chunked `calc_GCt_vec` to reduce temporary array
  memory, added in-place math and symmetry checks to `make_dQe_mat`, and added
  NaN/Inf guards to `make_SAe_mat`.
- **Nomenclature Rules**: Expanded `NOMENCLATURE.md` with station metadata
  (`cod`, `qlf`), statistics (`sts`, `rms`, `cor`, `nse`, `kge`), chunking
  (`chn`), cross-covariance operators (`deS`, `d0S`), and HTTP request
  exemptions.

## [2.0.0b5] - 2026-10-21

### Added

- **Unified CLI**: Introduced a centralized command-line interface leveraging
  subcommands (`rapid2 <group> <command>`) to route execution across discrete
  functional domains (`core`, `eval`, `prep`, `pull`, `v1v2`).
- **Parquet Comparison**: Added the `cmppqt` numerical regression utility to
  compare schema, row counts, and numerical differences between Parquet files.

### Changed

- **Architectural Refactor**: Reorganized the flat `core` and `cli` module
  structure into distinct subpackages (`base`, `cmds`, `core`, `eval`, `prep`,
  `pull`, `v1v2`) to separate low-level math and I/O from high-level
  orchestration.
- **Base Error Handling**: Constrained `try/except` blocks in the `base`
  library to target file-opening `IOError` calls using `raise ... from err`
  to preserve tracebacks. Replaced hardcoded `print()` warnings with standard
  `warnings.warn` calls.
- **Cleanup Script**: Rewrote `clean.sh` to use `find` operations rather than
  bash arrays for recursively targeting cache directories and `.DS_Store`
  files.
- **CI Verification Pipeline**: Updated testing loops in `TESTING.md` to
  reflect the new unified CLI subcommand syntax (`rapid2 core run`,
  `rapid2 eval cmpncf`, `rapid2 prep sample`).

## [2.0.0b4] - 2026-09-29

### Added

- **Data Assimilation (DA)**: Introduced Kalman Filter assimilation components
  (`calc_Kal_mat`, `make_dQe_mat`, `make_dQo_mat`, `calc_GCt_vec`,
  `make_SAe_mat`, `make_SA0_mat`) for integrating gauge observations
  dynamically during routing. This implementation is substantially modified
  from Emery et al., 2020 (DOI: 10.1175/JHM-D-19-0084.1). The averaging window
  is now shifted by one routing time step to align with code base and computed
  at runtime, the topological radius localization was replaced with a
  Gaspari-Cohn (GC) decay function, and covariance is now computed directly
  from standard deviation via GC decay.
- **Bias Correction (BC)**: Long-Term Inverse Routing (LTIR) was added with
  associated CLI utilities (`ltir_scl`, `ltir_cor`) and core functions
  (`calc_scl_vec`) to compute and apply scaling factors to external inflows.
  This was directly adapted from Collins et al., 2024
  (DOI: 10.1038/s41561-024-01421-5) but split in two steps to allow application
  to time ranges that potentially differ from that of observations.
- **Mathematical Utilities**: Added `calc_MBy_sca` to compute sparse matrix
  memory footprints and `calc_Nmn_mat` for Neumann series expansions.

### Changed

- **Sandbox Dataset (v11)**: Bumped Zenodo DOI to `10.5281/zenodo.23044811`,
  updating from `21248920`, and integrated the new Bias Correction (`BC`), Data
  Assimilation (`DA`) and Hybrid (`HY`)  baselines into the `dsandbox` fetcher.
- **CI Verification Pipeline**: Refactored the GitHub Actions CI workflow and
  `TESTING.md` to programmatically validate five distinct routing states (`TR`,
  `OL`, `BC`, `DA`, `HY`) using a bash loop.
- **Error Statistics Terminology**: Replaced variance (`Qout_var`, `Qext_var`)
  and covariance (`_cov`) metadata variables with standard deviation
  (`Qout_sdv`, `Qext_sdv`) in core preprocessing files (`prep_Qou_ncf`,
  `prep_Qex_ncf`).
- **Routing Matrices**: Renamed `make_Mus_mat` to `make_Msk_mat` to align
  with the semantic nomenclature, and applied minor code cleanups to the
  `updt_Mus_Qou` routing loop (removing a redundant variable assignment).

### Removed

- **Explicit Window Matrices**: Removed experimental explicit matrix builders
  (`make_Wdw_mat`, `make_Wdx_mat`) because the new `make_SAe_mat` and
  `make_SA0_mat` functions allow for exact, highly efficient computation of
  the selection operators without memory-intensive full matrix expansions.

## [2.0.0b3] - 2026-07-07

### Added

- **Sandbox Downloader (`dsandbox`)**: Introduced a CLI utility using `pooch`
  to automate the downloading of Sandbox synthetic datasets directly from
  Zenodo.
- **Model Equivalents (`subsampleqout`)**: Added a CLI utility to spatially and
  temporally sub-sample discharge outputs (`Qou`) to match observation
  locations and cadences, generating model equivalents (`Qme`).
- **Hydrograph Plotting (`hydrographs`)**: Added a CLI utility leveraging
  `toyplot` to generate standalone SVG hydrographs comparing observations
  (`Qob`) against model equivalents (`Qme`).
- **Dependencies**: Added `toyplot` (`>=2.1.0`) and `pooch` (`>=1.9.0`) to the
  core requirements.

### Changed

- **Riv ID Vector Reader**: Generalized `read_bas_vec.py` to `read_riv_vec.py`
  to support reading arbitrary subsets of river IDs (e.g., basins, observation
  gages).
- **Sandbox Dataset**: Updated the synthetic Sandbox test suite to exaggerate
  land surface model biases (missing baseflow, exaggerated amplitudes) using a
  "multiples-of-5" mathematical design. Updated the dataset source to Zenodo
  record (`21248920`).
- **Nomenclature Rules**: Expanded `NOMENCLATURE.md` to support observational
  data concepts (`Qob`, `Qme`), new array size bounds (`avl`, `act`), and plot
  formatting prefixes/suffixes (`hyd`, `svg`).

## [2.0.0b2] - 2026-06-16

### Added

- **Legacy Conversion Tool (`rapid1to2`)**: Introduced a new CLI utility to
  easily convert legacy RAPID1 `.csv` static files into the new RAPID2
  `.parquet` format.
- **Explicit Routing Matrices (`make_Wdx_mat`)**: Added an explicit routing
  matrix builder for time-averaged discharge over a window, using a time-lagged
  semi-implicit Muskingum method to bypass computationally expensive matrix
  inversions (this is highly EXPERIMENTAL).
- **Docker Hub Automation**: Added a step in the GitHub Actions CD pipeline to
  automatically sync the `README.md` to Docker Hub upon release.
- **Citation Update**: Added a new Zenodo DOI (`10.5281/zenodo.19393023`) to
  `CITATION.cff` and `README.md`.

### Changed

- **Parquet I/O Migration**: Transitioned the core I/O for network
  connectivity, parameters, and coordinate files from standard CSVs to Apache
  Parquet via `pyarrow`. This drastically improves read speeds and provides
  strict type enforcement.
- **Dependency Updates**: Added `pyarrow` (`>=24.0.0`) as a core project
  requirement. Added `pyarrow-stubs` and `parq-cli` to the developer
  dependencies.
- **Sandbox Updates**: Migrated the synthetic Sandbox test suite to use
  `.parquet` inputs and updated the dataset source to a new Zenodo record
  (`20671995`).
- **Documentation Overhaul**: Moved the tutorial from the repository to the
  external RAPID Hub documentation site. Updated `README.md` with new project
  badges (PyPI, Docker pulls, Linters) and modernized configuration examples.
- **Nomenclature Rules**: Updated the internal terminology guidelines
  (`NOMENCLATURE.md`) to reflect the new `pqt` format and include specific rule
  exemptions for `pyarrow` and `argparse` idioms.

## [2.0.0b1] - 2026-04-02

### Changed

- **Transition to Python**: Complete architectural shift from legacy Fortran 90
  to a modern, object-oriented Python 3 framework (RAPID2).
- **Project Structure**: Adopted standard Python packaging and a
  `pyproject.toml` ecosystem, replacing legacy Makefile builds.
- **Core Methodology**: Prioritized readability and integration with the modern
  scientific stack (NumPy, SciPy, netCDF4) while maintaining consistency with
  original Muskingum routing physics.
- **Standard Open Source Practices**: Implemented SLIM guidelines, including
  formalized `CODE_OF_CONDUCT`, `CODE_OF_COLLAB`, and `CONTRIBUTING`
  documentation.
- **Project Nomenclature**: Enhanced and formalized the original RAPID
  naming conventions within a strict `NOMENCLATURE.md` framework.

### Added

- **Initial Beta Release** of the Python 3 implementation.
- **Standardized CLI Tools** for river routing and data preprocessing.
- **Automated CI/CD Pipelines**: Enforced strict linting, formatting, and
  testing via GitHub Actions with deployment to Docker Hub and PyPI.
- **Modernized Testing Suite**: Transitioned to `doctest` and synthetic Sandbox
  experiments for rapid verification, replacing the full reproduction of past
  paper results.

[URL_KEEPCG]: https://keepachangelog.com/en/1.1.0/
[URL_SEMVER]: https://semver.org/spec/v2.0.0.html
