# Code Formatting Standards

This document defines the structural and formatting standards for files in
RAPID2. It complements our
[`NOMENCLATURE.md`][LOC_NOMENC]
and our
[`TESTING.md`][LOC_TSTING].

## 1. Command-Line Interface (`cmds/`)

All command-line commands in `rapid2` live in a single unified Click
dispatcher at `src/rapid2/cmds/_rapid2.py`, registered as the sole `rapid2`
entry point under `[project.scripts]` in `pyproject.toml`. Do not add
standalone `_<tool>.py` scripts.

### Structure Rules

- **Banners:** File headers, major sections (`# ***...`), and internal
  logic steps (`# ---...`) span exactly 79 characters.
- **Imports:** Imports form three blocks with one blank line between each:
  standard library, then third-party, then `from rapid2 import ...`.
- **Options:** Define shared `click.Option` objects (`opt_*`) at the top of
  `_rapid2.py` grouped by type (NetCDF, Parquet, SVG, YAML, directories,
  scalars) and reuse them across commands. Define command-specific options
  locally right above the command. Flags use the 3-letter short / descriptive
  long convention (`-nml` / `--namelist`, `-con` / `--connectivity`), include
  concise `help=` text matching the function docstrings, and set
  `show_default=True` on optional flags with defaults.
- **Groups & Commands:** Organize subcommands into `click.Group` objects
  (`grp_core`, `grp_pull`, `grp_prep`, `grp_eval`, `grp_v1v2`) and attach
  each command via `grp_<name>.add_command(click.Command(...))` pointing
  directly to its underlying library function as `callback`.
- **Overwrite Protection:** Keep `os.path.exists(...)` checks inside the
  underlying library functions (`core/`, `prep/`, `pull/`, `eval/`, `v1v2/`),
  raising `FileExistsError`. The CLI dispatcher catches `FileExistsError`
  uniformly, prints `WARNING - {e}. Skipping.`, and exits `0`.
- **Error Handling & Execution:** Wrap the Click invocation inside
  `def main() -> None:` with a global `try/except` block catching
  `FileExistsError` (warning + `sys.exit(0)`) and runtime errors (printing
  `ERROR - {e}` to `sys.stderr` + `sys.exit(1)`). The module ends with the
  `if __name__ == "__main__":` guard and a closing `End` banner.

### CLI Skeleton

```python
#!/usr/bin/env python3
# *****************************************************************************
# _rapid2.py
# *****************************************************************************

# Author:
# <Your Name>, <YYYY>-<YYYY>


# *****************************************************************************
# Import Python modules
# *****************************************************************************
import sys

import click

from rapid2 import __version__, prep


# *****************************************************************************
# Shared CLI Options
# *****************************************************************************
opt_con = click.Option(
    ["-con", "--connectivity", "con_pqt"],
    type=click.Path(),
    required=True,
    help="Network connectivity Parquet file.",
)


# *****************************************************************************
# rapid2 prep
# *****************************************************************************
grp_prep = click.Group("prep", help="Prepare input files for routing")

# -----------------------------------------------------------------------------
# rapid2 prep example
# -----------------------------------------------------------------------------
grp_prep.add_command(
    click.Command(
        "example",
        callback=prep.example,
        params=[opt_con],
        help="One sentence summary.",
    )
)


# *****************************************************************************
# Main CLI group & entry point
# *****************************************************************************
@click.group()
@click.version_option(version=__version__, prog_name="rapid2")
def cli() -> None:
    """RAPID2 command-line interface."""


cli.add_command(grp_prep)


def main() -> None:
    try:
        cli(standalone_mode=False)
    except FileExistsError as e:
        print(f"WARNING - {e}. Skipping.")
        sys.exit(0)
    except (IOError, ValueError, KeyError) as e:
        print(f"ERROR - {e}", file=sys.stderr)
        sys.exit(1)


# *****************************************************************************
# If executed as a script
# *****************************************************************************
if __name__ == "__main__":
    main()


# *****************************************************************************
# End
# *****************************************************************************
```

## 2. Base Library (`base/`)

Every internal base utility lives in `src/rapid2/base/` as a standalone file.
To maintain a strict 1:1 mapping across the library, the filename must exactly
match the name of the primary public function it contains, adhering strictly to
the semantic grammar rules established in [`NOMENCLATURE.md`][LOC_NOMENC].

### Structure Rules

- **Naming Alignment:** Filenames must copy the exact functional grammar
  pattern dictated by their algorithmic scope (e.g., readers follow
  `read_<dataset>_<structure2>.py`, updaters follow
  `updt_<concept>_<quantity>.py`, and makers follow
  `make_<concept>_<structure2>.py`).
- **Banners:** File headers, major sections (`# ***...`), and internal
  logic steps (`# ---...`) span exactly 79 characters.
- **Typing:** Strict type hinting is enforced. Use `numpy.typing`
  (`npt.NDArray`) with explicit inner types (e.g., `npt.NDArray[np.int32]`
  or `npt.NDArray[np.float64]`) for all array inputs and outputs.
- **Error Handling:** Let algorithmic violations (e.g., misaligned arrays,
  improper sorting) fail loudly by raising a `ValueError`. Keep `try/except`
  blocks strictly narrow around file-opening calls, catching `IOError` and
  using `raise IOError(...) from err` to preserve tracebacks without wrapping
  data parsing or array operations. Do not use `sys.exit(1)` or `print()`
  inside base library functions.
- **Sparse Matrices:** Heavy matrix representations of the river network
  must default to `csc_matrix` (`scipy.sparse`) to optimize operations and
  memory footprint.
- **NetCDF Attributes:** When deriving internal NetCDF files, safely copy
  specific global attributes (e.g., `title`, `institution`) by checking
  `if attr in f.ncattrs():`. Never bulk-copy all global attributes when
  updating files generated by `prep_skl_ncf`, as this overwrites their
  `source` and `history` tags. *Exception:* When downloading or repackaging
  external datasets (e.g., GLDAS2), bulk copying all original global metadata
  is permitted and encouraged to preserve data provenance.
- **Docstrings:** Every function must have a strict NumPy-style docstring
  containing a summary, `Parameters`, `Returns`, and `Examples` section.
- **Doctests:** The `Examples` section in the docstring must contain executable
  Python code (`>>>`) that serves as an automated test for `doctest`. These
  tests must strictly validate low-level abstractions, pure math arrays, and
  the metadata or schema of empty file skeletons.

### Base Skeleton

```python
#!/usr/bin/env python3
# *****************************************************************************
# new_base_func.py
# *****************************************************************************

# Author:
# <Your Name>, <YYYY>-<YYYY>


# *****************************************************************************
# Import Python modules
# *****************************************************************************
import numpy as np
import numpy.typing as npt


# *****************************************************************************
# Description of the function group
# *****************************************************************************
def new_base_func(
    IV_arg: npt.NDArray[np.int32],
) -> npt.NDArray[np.float64]:
    """Short summary of the function.

    Extended description of what the function does and how it integrates
    with the matrix-based routing or I/O.

    Parameters
    ----------
    IV_arg : ndarray[int32]
        Description of the input array.

    Returns
    -------
    ZV_out : ndarray[float64]
        Description of the output array.

    Examples
    --------
    >>> IV_arg = np.array([1, 2, 3], dtype=np.int32)
    >>> new_base_func(IV_arg)
    array([1., 2., 3.])
    """

    # -------------------------------------------------------------------------
    # Description of logical step
    # -------------------------------------------------------------------------
    ZV_out = IV_arg.astype(np.float64)

    return ZV_out


# *****************************************************************************
# End
# *****************************************************************************
```

## 3. Subpackages (`core/`, `prep/`, `pull/`, `eval/`, `v1v2/`)

The intermediate subpackages serve as the public API facade and orchestration
layers. Files within these directories generally inherit the structural rules
of the `base/` library, with a few necessary distinctions.

### Structure Rules

- **Inherited Standards:** Banners spanning 79 characters, strict type hinting
  with `numpy.typing`, narrow error handling for file I/O, and complete
  NumPy-style docstrings with executable `doctest` examples are strictly
  enforced, exactly as in `base/`. When testing file generation in doctests,
  strictly use numerical regression utilities (e.g., `rapid2.eval.cmpncf`
  or `rapid2.eval.cmppqt`) to compare outputs against a reference file rather
  than checking for file existence. Use the `_ref` suffix for reference
  files (e.g., `Qou_ref`).
- **Naming Relief:** Unlike the `base/` library, filenames and their primary
  functions in these directories are not strictly bound to the 4-character verb
  and 3-character semantic grammar. They use clean, descriptive names (e.g.,
  `run.py`, `couple.py`, `gldas2.py`) to provide a readable Python API.
- **Progress:** Any loops processing time-series or large dimensional data
  must utilize `tqdm` with a descriptive `desc` argument.
- **API Exports:** Each subpackage must contain an `__init__.py` file that
  explicitly exports its primary functions via the `__all__` list to maintain a
  clean top-level namespace.

## 4. Markdown Files (`*.md`)

To maintain clean diffs and a standardized visual layout, all Markdown files
must adhere to the following layout rules.

### Line Lengths

- **Hard Limit:** Line lengths must be kept as close to **79 characters** as
  possible, but **strictly no greater** (conforming to our `pymarkdown`
  configuration).
- **Exception:** Raw URL reference definitions that cannot be wrapped without
  breaking functionality are exempt from this limit and placed at the bottom
  preceded by a `<!-- pyml disable-num-lines 1 line-length -->` statement, and
  the actual number of lines can be adjusted accordingly .

### Lists

- **Unordered Lists:** Always use the hyphen (`-`) as the bullet delimiter. Do
  not use asterisks (`*`) or plus signs (`+`).

### Link Formatting Style

We strictly use **reference-style links** at the bottom of the document to keep
the body text readable and clear of URL clutter.

- Inline links (e.g., `[text](URL)`) are **not permitted** in main body text.
- Use shorthand references in prose: `[Link Text][REF_NAME]`.
- Place all definitions at the bottom of the file, sorted logically, structured
  as: ```[REF_NAME]: https://example.com/path/to/resource```
- **Link Reference Naming Conventions:**
  - Prefix using `URL_` for external websites (e.g., `[URL_DA2011]`).
  - Prefix using `BDG_` for badges (e.g., `[BDG_ZENODO]`).
  - Prefix using `LOC_` for relative local repository paths (e.g.,
    `[LOC_NOMENC]`).
    - **Rule:** Use `LOC_` for internal files *unless* the markdown file is
      published to external registries (e.g., `README.md` distributed to
      PyPI/Docker). Such registry-facing files must use absolute GitHub URLs to
      prevent 404s on external sites.
  - Use strictly UPPERCASE and restrict the shorthand name following the
    prefix to exactly 6 characters.
    - **Padding Rule:** If the logical name is shorter than 6 characters, pad
      it using underscores (`_`). Prefer pre-padding the shorthand (e.g.,
      `[LOC__STYLE]`, `[URL__AMMOS]`) or internal padding to meet the strict
      length requirement.

[LOC_NOMENC]: NOMENCLATURE.md
[LOC_TSTING]: TESTING.md
