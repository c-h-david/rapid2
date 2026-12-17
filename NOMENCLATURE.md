# Nomenclature

This document defines the canonical naming system used in RAPID2 for data
structures, files, and functions. The goal is to ensure consistency, clarity,
and quick recognition across the codebase.

RAPID2 uses groups of one, three, or four semantic characters to unify names
across structures, files, and functions. This document serves as a quick
reference for these naming conventions.

## Enforcement

These guidelines are strictly enforced for the core routing model
(`_rapid2.py`), the `rapid2` library, and all internal data utilities (e.g.,
`_cmpncf.py`, `_cpllsm.py`).

The download utility (`_dgldas2.py`) is formally exempt from strict checking
to accommodate external API terminology.

## Semantic singleton

> These are used exclusively as prefixes in data structure names.

### `<type>`

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `I`  | Integer (static)   | Used for IDs, static counters, and fixed sizes. |
| `J`  | Integer (iterated) | Used for loop indices and evolving variables.   |
| `Z`  | Float              | Used for discharge, coordinates, parameters.    |
| `Y`  | String/character   | Used for variable names and text labels.        |
| `B`  | Boolean            | Used for logical masks and status flags.        |
| `A`  | Any                | Heterogeneous types.                            |

### `<structure1>`

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `S`  | Scalar (0-D)       | A single value.                                 |
| `V`  | Vector (1-D)       | A 1-dimensional sequence or array of values.    |
| `M`  | Matrix (2-D)       | A 2-dimensional sequence or grid of values.     |
| `T`  | Table/Dictionary   | A mapping of keys to values (hash tables).      |

## Semantic Triplets

> These triplets appear consistently in the naming of data structures, files,
> and functions to define the subject or target.

### `<quantity>`

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `riv`| River ID           | Unique identifier for each river reach (-).     |
| `dwn`| Downstream ID      | Downstream identifier (-).                      |
| `cod`| Station code       | Unique string identifier for each gauge (-).    |
| `qlf`| Qualifier          | Data quality flag                               |
| `kpr`| k parameter        | Muskingum parameter k (s).                      |
| `xpr`| x parameter        | Muskingum parameter x (-).                      |
| `C1p`| C1 parameter       | Muskingum parameter C1 (-).                     |
| `C2p`| C2 parameter       | Muskingum parameter C2 (-).                     |
| `C3p`| C3 parameter       | Muskingum parameter C3 (-).                     |
| `tim`| Time               | Time stamps for simulation steps (s).           |
| `dtR`| Delta-T Routing    | Duration of Muskingum routing time step (s).    |
| `dtE`| Delta-T External   | Duration of external forcing time step (s).     |
| `dtO`| Delta-T Observation| Duration of observational time step (s).        |
| `rat`| Ratio              | Integer ratio between two time steps (-).       |
| `Qex`| External inflow    | Flow of water entering from exterior (m^3/s).   |
| `Qou`| Outflow discharge  | Flow of water exiting each reach (m^3/s).       |
| `Qob`| Observed discharge | Flow of water from observations (m^3/s).        |
| `Qme`| Model equivalent   | Model equivalent to observations (m^3/s).       |
| `Qdi`| Discon. discharge  | Flow of water in disconnected network (m^3/s).  |
| `dQo`| Delta Qob          | Difference between observations & simulations.  |
| `dQe`| Delta Qex          | Correction applied to external inflow.          |
| `lqe`| Little q ext       | External inflow (observation space) (m^3/s)     |
| `Vol`| Volume             | Volume of water stored in the reach (m^3).      |
| `lon`| Longitude          | Representative longitude of the reach (°).      |
| `lat`| Latitude           | Representative latitude of the reach (°).       |
| `lkm`| Length             | Linear distance or length (km).                 |
| `skm`| Contributing area  | Area of the contributing catchment (km^2).      |
| `scl`| Scaling factor     | Multiplier for scaling or unit conversion (-).  |
| `frc`| Fraction           | Dimensionless proportion of a quantity (-).     |
| `rsf`| Surface runoff     | Flow of water over the land surface (kg/m^2/s). |
| `rsb`| Subsurface runoff  | Flow of water within the subsurface (kg/m^2/s). |
| `run`| Total runoff       | Total surface and subsurface runoff (kg/m^2/s). |
| `0bi`| Zero-based i index | First dimension index (Python-native) (-).      |
| `0bj`| Zero-based j index | Second dimension index (Python-native) (-).     |
| `1bi`| One-based i index  | First dimension index (Fortran-native) (-).     |
| `1bj`| One-based j index  | Second dimension index (Fortran-native) (-).    |
| `fll`| Fill value         | Missing data or masked data (-).                |
| `val`| Generic value      | Generic value being compared (varies).          |
| `adf`| Absolute difference| Absolute difference (>=0) in `val` (varies).    |
| `rdf`| Relative difference| Relative difference (>=0) in `val` (-).         |
| `atl`| Absolute tolerance | Acceptable absolute difference (varies).        |
| `rtl`| Relative tolerance | Acceptable relative difference (-).             |
| `MBy`| Megabytes          | Memory size footprint (MB).                     |

### `<dataset>`

> Datasets represent file origins. A dataset can share its name with its
> primary quantity (e.g., `Qou`), or use a unique triplet for its context.

| Code | Meaning            | Notes (netCDF Dataset pointer)                  |
| ---- | ------------------ | ----------------------------------------------- |
| `nml`| Namelist           | Configuration and input file paths.             |
| `bas`| Basin              | Simulated subset of the full routing network.   |
| `con`| Connectivity       | River network connectivity.                     |
| `cpl`| Coupling           | Land surface model to river network mapping.    |
| `crd`| Coordinates        | Geospatial longitude and latitude data.         |
| `obs`| Observations       | Observed subset of the full routing network.    |
| `lsm`| Land surface model | External boundary condition forcing data. (`c`) |
| `m3r`| External volume    | Legacy file format for external volume. (`d`)   |
| `Q00`| Initial outflow    | Initial outflow state of the network. (`e`)     |
| `Qex`| External inflow    | NetCDF file containing forcing data. (`f`)      |
| `Qou`| Outflow discharge  | NetCDF file containing routing results. (`g`)   |
| `Qfi`| Final outflow      | Final outflow state of the network. (`h`)       |
| `Qob`| Observed discharge | NetCDF file containing observations. (`o`)      |
| `Qme`| Model equivalent   | NetCDF file containing model equivalent. (`m`)  |
| `skl`| Skeleton           | Empty netCDF file structure for init. (`s`)     |
| `std`| Standard           | Core metadata like time and coordinates. (`s`)  |
| `prv`| Previous           | File from a prior run. (`p`)                    |
| `now`| Current            | File from another run. (`n`)                    |
| `hyd`| Hydrograph         | Time-series plot.                               |
| `sts`| Statistics         | Hydrograph performance and error metrics.       |
| `xyp`| X-Y Plot           | Scatter plots for statistical comparisons.      |
| `cdf`| Distribution       | Cumulative distribution plots.                  |

### `<qualifier>`

#### Size Guarantees

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `tot`| Total network      | Length is `IS_riv_tot` (entire routing domain). |
| `bas`| Basin subset       | Length is `IS_riv_bas` (simulated subset).      |
| `avl`| Available gages    | Length is `IS_riv_avl` (all observed reaches).  |
| `act`| Active gages       | Length is `IS_riv_act` (used for correction).   |
| `all`| All values         | Array length equals `IS_tim_all`.               |
| `lsm`| Land surface model | Array dimensions match LSM grid (e.g., lat/lon).|
| `chn`| Chunk subset       | A segmented slice or subset of a larger array.  |

#### Temporal States

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `prv`| Previous value     | Previous state of a dynamic variable.           |
| `now`| Current value      | Current state of a dynamic variable.            |
| `avg`| Average value      | Time-averaged dynamic variable.                 |
| `tmp`| Temporary value    | Non-persistent, for computation or validation.  |
| `iso`| ISO-8601 format    | Standard ISO-8601 date or interval string.      |

#### Bounds and Extremes

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `max`| Maximum value      | Maximum bound or peak of a variable.            |
| `min`| Minimum value      | Minimum bound or floor of a variable.           |

#### Dates and Intervals

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `iso`| ISO-8601 format    | Standard ISO-8601 date or interval string.      |
| `beg`| Beginning          | Start of a date range, interval, or time slice. |
| `end`| Ending             | End of a date range, interval, or time slice.   |

#### Origins and Timescales

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `Qex`| External inflow    | Associated with the external forcing timescale. |
| `Qob`| Observed discharge | Associated with the observation timescale.      |

#### Error statistics and Goodness of Fit

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `bia`| Bias               | Mean error.                                     |
| `sdv`| Standard deviation | Standard deviation of errors.                   |
| `cov`| Covariance         | Covariance of errors.                           |
| `inf`| Inflation          | Artificial error inflation.                     |
| `rms`| RMSE               | Root Mean Square Error.                         |
| `cor`| Correlation        | Pearson correlation coefficient.                |
| `nse`| Nash-Sutcliffe     | Nash-Sutcliffe Efficiency.                      |
| `kge`| Kling-Gupta        | Modified Kling-Gupta Efficiency.                |

### `<concept>`

> Algorithmic abstractions related to linear algebra and routing physics.

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `Idt`| Identity matrix    | A must-have matrix for linear algebra.          |
| `Net`| Network matrix     | Represents topological connectivity.            |
| `Dis`| Disconnected Net   | Disconnected network matrix topology.           |
| `Sel`| Selection matrix   | Maps active observation gauges to river reaches.|
| `CCC`| Muskingum CCC      | C1, C2, and C3 Muskingum parameter matrices.    |
| `ICN`| Identity minus C1N | Linear system matrix for Muskingum routing.     |
| `ImN`| Identity minus Net | Linear system matrix for Lumped routing.        |
| `ImD`| Identity minus Dis | Linear system matrix for disconnected routing.  |
| `Msk`| Muskingum physics  | Overarching Muskingum routing method & matrices.|
| `Aex`| Ae operator        | Window mapping operator for external forcing.   |
| `A00`| A0 operator        | Window mapping operator for initial state.      |
| `SAe`| Sel × Aex operator | Selection-multiplied Aex operator matrix.       |
| `SA0`| Sel × A00 operator | Selection-multiplied A00 operator matrix.       |
| `deS`| dQe × SAe^T operat.| Inflow-to-observation error cross-cov.          |
| `d0S`| dQ0 × SA0^T operat.| Initial-state-to-observation error cross-cov.   |
| `Nmn`| Neumann series     | The Neumann series expansion matrix.            |
| `Lmp`| Lumped             | The Lumped routing physics and matrices.        |
| `Mus`| Muskingum Operator | Transitive propagation matrix (I - C1 N)^-1.    |
| `Kal`| Kalman operator    | Kalman filter routing & assimilation matrices.  |
| `GCt`| Gaspari-Cohn       | Gaspari-Cohn tapering piecewise polynomial.     |

### `<structure2>` (Memory Destinations)

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `sca`| Scalar             | A 0-dimensional single value in memory.         |
| `vec`| Vector             | A 1-dimensional array in memory.                |
| `mat`| Matrix             | A 2-dimensional sparse matrix in memory.        |
| `tbl`| Table              | A dictionary or hash table in memory.           |

### `<format>` (Disk Destinations)

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
| `csv`| Comma Separated    | Used for tabular text data and parameters.      |
| `pqt`| Parquet            | Used for fast, columnar binary data.            |
| `ncf`| NetCDF             | Used for scientific multi-dimensional data.     |
| `yml`| YAML               | Used for model configuration inputs.            |
| `svg`| Scalable Vector    | Used for vector-based plots and visualizations. |
| `dir`| Directory          | Used for directory paths.                       |

## Semantic Quadruplets

### `<verb>`

> Exactly four characters dictating the function's action and destination.

| Code | Meaning            | Notes                                           |
| ---- | ------------------ | ----------------------------------------------- |
|`read`| Disk --> Memory    | Loads static data from files into RAM.          |
|`make`| Memory --> Memory  | Assembles arrays into complex structures.       |
|`prep`| Memory --> Disk    | Initializes a file with static data.            |
|`chck`| Memory --> Void    | Check arrays from file; raises error or logs.   |
|`calc`| Memory --> Memory  | Computes a static mathematical parameter.       |
|`updt`| Memory --> Memory  | Advances a dynamic state through the time loop. |
|`assm`| Memory --> Memory  | Assimilates observations to correct a state.    |

## Data Structure Names

**Pattern:** `<type><structure1>_<quantity>_[<qualifier>]` **or**
`<type><structure1>_<concept>`

**Examples:**

| Code             | Meaning            | Notes                               |
| ---------------- | ------------------ | ----------------------------------- |
| `IV_riv_tot`     | Total river IDs    | Integer vector of all river IDs.    |
| `IV_tim_all`     | All time stamps    | Integer vector of all time stamps.  |
| `ZV_lat_tot`     | Total latitudes    | Float vector of all latitudes.      |
| `ZM_Net`         | Network matrix     | Float matrix of network connect.    |

**Exemptions:**

The following are exempt from strict triplet checking, though they must
still obey the `<type><structure1>_` prefix:

- **Algebraic Idioms:** Data structures representing pure mathematical
  abstractions confined within a single function (e.g., right-hand side vectors
  `rhs` or `rh1`, equation denominators `den`, temporary abstract masks like
  `tmp`, Greek letter placeholders like `Alp`, `Bet`, or `Omg`, or
  mathematical properties like `nlp` for nilpotent).
- **Sparse Matrix Idioms:** Standard coordinate arrays used for sparse matrix
  assembly (`row`, `col`, `val`).
- **CLI Dispatch Idioms:** Standard string variables used exclusively within
  the command-line dispatcher (e.g., `YS_grp` for group, `YS_cmd` for command).

The following are exempt from strict triplet checking and `<type><structure1>_`
prefix:

- **Argparse Idioms:** Conventional variables representing standard parsing
  interfaces (e.g., `args`, `parser`) when used strictly for configuration
  parsing.
- **HTTP Request Idioms:** Conventional variables representing parameters,
  objects, or data handled during web requests (e.g., `payload`, `params`,
  `response`, `data`, `record`, `item`) to maintain standard syntax with HTTP
  and JSON libraries.
- **PyArrow Toolbox Idioms:** Handles and configuration objects used as
  transient interfaces during fast file I/O operations (e.g., `table`,
  `read_options`) to maintain standard syntax with the `pyarrow` library.
- **NetCDF Toolbox Idioms:** Handles for `netCDF4` objects to maintain direct
  mapping with disk-level structures:
  - **Datasets:** Must use the single character assigned in the `<dataset>`
    table "Notes" column, if available (e.g., `f`, `g`).
  - **Variables/Dimensions:** Must match the exact string name of the target
    item (e.g., `Qout = g.createVariable("Qout", ...)`).
  - **Dynamic Iteration:** The generic labels `name`, `var`, and `dim` are
    permitted during loops.
- **Plotting Toolbox Idioms:** Conventional handles and configuration objects
  used exclusively for rendering visualizations with libraries like `toyplot`
  (e.g., `canvas`, `axes`, `canvas_width`, `canvas_height`, or `mark_`
  prefixes).

## File Names

**Pattern:** `<dataset>_<format>`

**Examples:**

| Code             | Meaning            | Notes                               |
| ---------------- | ------------------ | ----------------------------------- |
| `bas_pqt`        | Basin info         | Parquet file with subset of IDs.    |
| `Qex_ncf`        | External inflow    | NetCDF file containing forcing data.|
| `nml_yml`        | Namelist           | YAML file for model configuration.  |
| `hyd_svg`        | Hydrograph plot    | SVG file containing hydrographs.    |
| `trg_dir`        | Target directory   | Directory where files are saved.    |

## Function Names

**Functional Scope:** To maintain mathematical clarity, functions are reserved
for heavy I/O, complex assembly, or physics routines. Simple operations—such
as unit conversions or array equality checks—should remain inline to reduce
cognitive load and preserve the visibility of the naming grammar.

### Readers (Disk -> Memory)

**Pattern:** `read_<dataset>_<structure2>()` **or**
`read_<quantity>_<structure2>`

**Examples:**

| Code             | Meaning            | Notes                               |
| ---------------- | ------------------ | ----------------------------------- |
| `read_bas_vec()` | Read basin vector  | Loads basin IDs into a 1D array.    |
| `read_con_vec()` | Read connectivity  | Loads connectivity into 1D arrays.  |
| `read_cpl_vec()` | Read coupling      | Loads mapping indices into arrays.  |
| `read_nml_tbl()` | Read namelist      | Loads configuration into a dict.    |

### Makers (Memory -> Memory)

**Pattern:** `make_<quantity>_<structure2>()`
**or** `make_<concept>_<structure2>()`

**Examples:**

| Code             | Meaning            | Notes                               |
| ---------------- | ------------------ | ----------------------------------- |
| `make_0bi_tbl()` | Make 0-base index  | Builds dictionary mapping to 0bi.   |
| `make_Net_mat()` | Make network mat   | Assembles connectivity matrix.      |
| `make_CCC_mat()` | Make CCC matrix    | Assembles C1, C2, C3 matrices.      |
| `make_Msk_mat()` | Make Muskingum mat | Assembles linear system matrices.   |

### Preparers (Memory -> Disk)

**Pattern:** `prep_<dataset>_<format>()`

**Examples:**

| Code             | Meaning            | Notes                               |
| ---------------- | ------------------ | ----------------------------------- |
| `prep_skl_ncf()` | Prepare skeleton   | Initializes `skl_ncf` file.         |
| `prep_Qou_ncf()` | Prepare Qou file   | Initializes `Qou_ncf` file.         |

### Checkers (Memory -> Void)

**Pattern:** `chck_<dataset>()` **or** `chck_<concept>()`

**Examples:**

| Code             | Meaning            | Notes                               |
| ---------------- | ------------------ | ----------------------------------- |
| `chck_bas()`     | Check basin.       | Validates upstream/downstream sort. |
| `chck_cpl()`     | Check coupling     | Validates null indices and areas.   |
| `chck_Kal()`     | Check Kalman       | Validates assimilation matrices.    |

### Updaters (State -> State)

**Pattern:** `updt_<concept>_<quantity>()`

**Examples:**

| Code             | Meaning            | Notes                               |
| ---------------- | ------------------ | ----------------------------------- |
| `updt_mus_Qou()` | Update Muskingum   | Routes `Qou` flow forward.          |

### Assimilators (State -> State)

**Pattern:** `assm_<concept>_<quantity>()`

**Examples:**

| Code             | Meaning            | Notes                               |
| ---------------- | ------------------ | ----------------------------------- |
| `assm_mus_Qex()` | Assimilate Kalman  | Corrects `Qex` using observations.  |
