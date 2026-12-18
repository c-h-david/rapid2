#!/usr/bin/env python3
# *****************************************************************************
# _rapid2.py
# *****************************************************************************

# Author:
# Cedric H. David, 2026-2026


# *****************************************************************************
# Import Python modules
# *****************************************************************************
import sys

import click
import numpy as np

from rapid2 import __version__, base, core, eval, prep, pull, v1v2


# *****************************************************************************
# Main
# *****************************************************************************
def main() -> None:
    try:
        grp_root()
    except FileExistsError as e:
        print(f"WARNING - {e}. Skipping.")
        sys.exit(0)
    except (IOError, ValueError, KeyError) as e:
        print(f"ERROR - {e}", file=sys.stderr)
        sys.exit(1)


# *****************************************************************************
# Shared CLI Options
# *****************************************************************************

# -----------------------------------------------------------------------------
# NetCDF files
# -----------------------------------------------------------------------------
opt_Qex = click.Option(
    ["-Qex", "--external_inflow", "Qex_ncf"],
    type=click.Path(),
    required=True,
    help="External inflow (Qex) NetCDF file.",
)
opt_Q00 = click.Option(
    ["-Q00", "--initial_outflow", "Q00_ncf"],
    type=click.Path(),
    required=True,
    help="Initial discharge (Q00) NetCDF file.",
)
opt_Qou = click.Option(
    ["-Qou", "--outflow", "Qou_ncf"],
    type=click.Path(),
    required=True,
    help="Outflow discharge (Qou) NetCDF file.",
)
opt_Qfi = click.Option(
    ["-Qfi", "--final_outflow", "Qfi_ncf"],
    type=click.Path(),
    required=True,
    help="Final discharge state (Qfi) NetCDF file.",
)
opt_Qob = click.Option(
    ["-Qob", "--observations", "Qob_ncf"],
    type=click.Path(),
    required=True,
    help="Observed discharge (Qob) NetCDF file.",
)
opt_Qme = click.Option(
    ["-Qme", "--model_equivalent", "Qme_ncf"],
    type=click.Path(),
    required=True,
    help="Model equivalent (Qme) NetCDF file.",
)
opt_lsm = click.Option(
    ["-lsm", "--land_surface_model", "lsm_ncf"],
    type=click.Path(),
    required=True,
    help="Land Surface Model (LSM) NetCDF file.",
)
opt_std = click.Option(
    ["-std", "--standard", "std_ncf"],
    type=click.Path(),
    required=True,
    help="RAPID NetCDF file to modify in place.",
)

# -----------------------------------------------------------------------------
# Parquet files
# -----------------------------------------------------------------------------
opt_con = click.Option(
    ["-con", "--connectivity", "con_pqt"],
    type=click.Path(),
    required=True,
    help="Network connectivity Parquet file.",
)
opt_kpr = click.Option(
    ["-kpr", "--k_parameter", "kpr_pqt"],
    type=click.Path(),
    required=True,
    help="Muskingum k parameter Parquet file.",
)
opt_xpr = click.Option(
    ["-xpr", "--x_parameter", "xpr_pqt"],
    type=click.Path(),
    required=True,
    help="Muskingum x parameter Parquet file.",
)
opt_bas = click.Option(
    ["-bas", "--basin", "bas_pqt"],
    type=click.Path(),
    required=True,
    help="Basin subset Parquet file.",
)
opt_obs = click.Option(
    ["-obs", "--observed_reaches", "obs_pqt"],
    type=click.Path(),
    required=True,
    help="Observed river reaches Parquet file.",
)
opt_crd = click.Option(
    ["-crd", "--coordinates", "crd_pqt"],
    type=click.Path(),
    required=True,
    help="Reach coordinates Parquet file.",
)
opt_cpl = click.Option(
    ["-cpl", "--coupling", "cpl_pqt"],
    type=click.Path(),
    required=True,
    help="Land Surface Model coupling Parquet file.",
)
opt_scl = click.Option(
    ["-scl", "--scalar", "scl_pqt"],
    type=click.Path(),
    required=True,
    help="LTIR scaling factors Parquet file.",
)

# -----------------------------------------------------------------------------
# Placeholder files
# -----------------------------------------------------------------------------
opt_prv = {
    fmt: click.Option(
        ["-prv", "--previous", f"prv_{fmt}"],
        type=click.Path(),
        required=True,
        help="Previous/baseline file.",
    )
    for fmt in ("ncf", "pqt")
}
opt_now = {
    fmt: click.Option(
        ["-now", "--now", f"now_{fmt}"],
        type=click.Path(),
        required=True,
        help="Current/new file.",
    )
    for fmt in ("ncf", "pqt")
}

# -----------------------------------------------------------------------------
# SVG files
# -----------------------------------------------------------------------------
opt_hyd = click.Option(
    ["-hyd", "--hyd_svg", "hyd_svg"],
    type=click.Path(),
    required=True,
    help="Output hydrograph SVG file (appends river IDs).",
)

# -----------------------------------------------------------------------------
# YAML files
# -----------------------------------------------------------------------------
opt_nml = click.Option(
    ["-nml", "--namelist", "nml_yml"],
    type=click.Path(),
    required=True,
    help="YAML configuration namelist file.",
)

# -----------------------------------------------------------------------------
# Directories
# -----------------------------------------------------------------------------
opt_tgt = click.Option(
    ["-tgt", "--target_directory", "tgt_dir"],
    type=click.Path(),
    required=True,
    help="Target directory for downloaded files.",
)

# -----------------------------------------------------------------------------
# Scalar values
# -----------------------------------------------------------------------------
opt_dtO = click.Option(
    ["-dtO", "--time_step", "IS_dtO"],
    type=np.int32,
    required=True,
    help="Observational time cadence in seconds (e.g., 86400).",
)
opt_frc = click.Option(
    ["-frc", "--fraction", "ZS_frc"],
    type=np.float64,
    required=True,
    help="Scalar proportion of mean flow magnitude.",
)
opt_max = click.Option(
    ["-max", "--maximum", "ZS_Qou_max"],
    type=float,
    required=True,
    help="Maximum y-axis discharge value for plots.",
)
opt_rtl = click.Option(
    ["-rtl", "--relative_tolerance", "ZS_rtl"],
    type=np.float64,
    default=0.0,
    show_default=True,
    required=False,
    help="Acceptable relative tolerance threshold.",
)
opt_atl = click.Option(
    ["-atl", "--absolute_tolerance", "ZS_atl"],
    type=np.float64,
    default=0.0,
    show_default=True,
    required=False,
    help="Acceptable absolute tolerance threshold.",
)
opt_tim = click.Option(
    ["-tim", "--time", "YS_tim_iso"],
    type=str,
    metavar="ISO_TIME",
    required=True,
    help="Time period as YYYY, YYYY-MM, or YYYY-MM-DD/YYYY-MM-DD.",
)


# *****************************************************************************
# rapid2 core
# *****************************************************************************
grp_core = click.Group(name="core", help="Core routing and correction")

# -----------------------------------------------------------------------------
# rapid2 core ltir
# -----------------------------------------------------------------------------
grp_core.add_command(
    click.Command(
        "ltir",
        callback=core.ltir,
        params=[opt_prv["ncf"], opt_scl, opt_now["ncf"]],
        help="Apply inflow bias correction",
    )
)

# -----------------------------------------------------------------------------
# rapid2 core run
# -----------------------------------------------------------------------------
grp_core.add_command(
    click.Command(
        "run",
        callback=lambda nml_yml: core.run(**base.read_nml_tbl(nml_yml)),
        params=[opt_nml],
        help="Run the core matrix routing model",
    )
)


# *****************************************************************************
# rapid2 pull
# *****************************************************************************
grp_pull = click.Group(name="pull", help="Data download commands")

# -----------------------------------------------------------------------------
# rapid2 pull sandbox
# -----------------------------------------------------------------------------
grp_pull.add_command(
    click.Command(
        "sandbox",
        callback=pull.sandbox,
        params=[opt_tgt],
        help="Download Sandbox data",
    )
)

# -----------------------------------------------------------------------------
# rapid2 pull gldas2
# -----------------------------------------------------------------------------
opt_phs = click.Option(
    ["-phs", "--phase", "YS_phs"],
    type=str,
    required=True,
    help="GLDAS-2 phase number (e.g., '2.0', '2.1').",
)
opt_mod = click.Option(
    ["-mod", "--model", "YS_mod"],
    type=str,
    required=True,
    help="Land surface model name (e.g., 'CLSM', 'NOAH', 'VIC').",
)

grp_pull.add_command(
    click.Command(
        "gldas2",
        callback=pull.gldas2,
        params=[opt_phs, opt_mod, opt_tim, opt_lsm],
        help="Download raw GLDAS2 data",
    )
)

# -----------------------------------------------------------------------------
# rapid2 pull usgs
# -----------------------------------------------------------------------------
grp_pull.add_command(
    click.Command(
        "usgs",
        callback=pull.usgs,
        params=[opt_obs, opt_tim, opt_Qob],
        help="Download USGS daily discharge data",
    )
)


# *****************************************************************************
# rapid2 prep
# *****************************************************************************
grp_prep = click.Group(name="prep", help="Data preparation commands")

# -----------------------------------------------------------------------------
# rapid2 prep coldinit
# -----------------------------------------------------------------------------
grp_prep.add_command(
    click.Command(
        "coldinit",
        callback=prep.coldinit,
        params=[opt_Qex, opt_Q00],
        help="Generate cold-start states",
    )
)

# -----------------------------------------------------------------------------
# rapid2 prep warminit
# -----------------------------------------------------------------------------
grp_prep.add_command(
    click.Command(
        "warminit",
        callback=prep.warminit,
        params=[opt_Qex, opt_con, opt_bas, opt_Q00],
        help="Generate warm-start states",
    )
)

# -----------------------------------------------------------------------------
# rapid2 prep couple
# -----------------------------------------------------------------------------
grp_prep.add_command(
    click.Command(
        "couple",
        callback=prep.couple,
        params=[opt_lsm, opt_con, opt_crd, opt_cpl, opt_Qex],
        help="Map LSM grids to river networks",
    )
)

# -----------------------------------------------------------------------------
# rapid2 prep ltir
# -----------------------------------------------------------------------------
grp_prep.add_command(
    click.Command(
        "ltir",
        callback=prep.ltir,
        params=[opt_con, opt_bas, opt_Qex, opt_Qob, opt_scl],
        help="Compute LTIR scalars",
    )
)

# -----------------------------------------------------------------------------
# rapid2 prep sample
# -----------------------------------------------------------------------------
grp_prep.add_command(
    click.Command(
        "sample",
        callback=prep.sample,
        params=[opt_Qou, opt_obs, opt_dtO, opt_Qme],
        help="Align NetCDF data to gauges",
    )
)

# -----------------------------------------------------------------------------
# rapid2 prep error
# -----------------------------------------------------------------------------
grp_prep.add_command(
    click.Command(
        "error",
        callback=prep.error,
        params=[opt_std, opt_frc],
        help="Populate error standard deviation",
    )
)


# *****************************************************************************
# rapid2 eval
# *****************************************************************************
grp_eval = click.Group(name="eval", help="Evaluation and plotting commands")

# -----------------------------------------------------------------------------
# rapid2 eval graph
# -----------------------------------------------------------------------------
grp_eval.add_command(
    click.Command(
        "graph",
        callback=eval.graph,
        params=[opt_Qob, opt_Qme, opt_max, opt_hyd],
        help="Generate SVG hydrographs",
    )
)

# -----------------------------------------------------------------------------
# rapid2 eval cmpncf
# -----------------------------------------------------------------------------
grp_eval.add_command(
    click.Command(
        "cmpncf",
        callback=eval.cmpncf,
        params=[opt_prv["ncf"], opt_now["ncf"], opt_rtl, opt_atl],
        help="Compare NetCDF files",
    )
)

# -----------------------------------------------------------------------------
# rapid2 eval cmppqt
# -----------------------------------------------------------------------------
grp_eval.add_command(
    click.Command(
        "cmppqt",
        callback=eval.cmppqt,
        params=[opt_prv["pqt"], opt_now["pqt"], opt_rtl, opt_atl],
        help="Compare Parquet files",
    )
)


# *****************************************************************************
# rapid2 v1v2
# *****************************************************************************
grp_v1v2 = click.Group(name="v1v2", help="Legacy RAPID1 migration commands")

# -----------------------------------------------------------------------------
# rapid2 v1v2 static
# -----------------------------------------------------------------------------
opt_con_csv = click.Option(
    ["-con", "--connectivity", "con_csv"],
    type=click.Path(),
    required=True,
    help="Legacy connectivity CSV file.",
)
opt_bas_csv = click.Option(
    ["-bas", "--basin", "bas_csv"],
    type=click.Path(),
    required=False,
    help="Legacy basin CSV file.",
)
opt_kpr_csv = click.Option(
    ["-kpr", "--k_parameter", "kpr_csv"],
    type=click.Path(),
    required=False,
    help="Legacy k parameter CSV file.",
)
opt_xpr_csv = click.Option(
    ["-xpr", "--x_parameter", "xpr_csv"],
    type=click.Path(),
    required=False,
    help="Legacy x parameter CSV file.",
)
opt_crd_csv = click.Option(
    ["-crd", "--coordinates", "crd_csv"],
    type=click.Path(),
    required=False,
    help="Legacy coordinates CSV file.",
)
opt_cpl_csv = click.Option(
    ["-cpl", "--coupling", "cpl_csv"],
    type=click.Path(),
    required=False,
    help="Legacy coupling CSV file.",
)

grp_v1v2.add_command(
    click.Command(
        "static",
        callback=v1v2.static,
        params=[
            opt_con_csv,
            opt_bas_csv,
            opt_kpr_csv,
            opt_xpr_csv,
            opt_crd_csv,
            opt_cpl_csv,
        ],
        help="Upgrade RAPID1 CSV to Parquet",
    )
)

# -----------------------------------------------------------------------------
# rapid2 v1v2 inflow
# -----------------------------------------------------------------------------
opt_m3r = click.Option(
    ["-m3r", "--external_volume", "m3r_ncf"],
    type=click.Path(),
    required=True,
    help="Legacy external inflow volume (m3_riv) NetCDF file.",
)

grp_v1v2.add_command(
    click.Command(
        "inflow",
        callback=v1v2.inflow,
        params=[opt_m3r, opt_Qex],
        help="Convert volumes to flow rates",
    )
)


# *****************************************************************************
# CLI Hierarchy
# *****************************************************************************
grp_root = click.Group(
    name="rapid2",
    help="RAPID2 Unified Command Line Interface",
)
click.version_option(__version__, prog_name="rapid2")(grp_root)

grp_root.add_command(grp_core)
grp_root.add_command(grp_pull)
grp_root.add_command(grp_prep)
grp_root.add_command(grp_eval)
grp_root.add_command(grp_v1v2)


# *****************************************************************************
# If executed as a script
# *****************************************************************************
if __name__ == "__main__":
    main()


# *****************************************************************************
# End
# *****************************************************************************
