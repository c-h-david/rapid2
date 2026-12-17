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

from rapid2 import __version__, core, eval, prep, pull, v1v2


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
)
opt_Q00 = click.Option(
    ["-Q00", "--initial_outflow", "Q00_ncf"],
    type=click.Path(),
    required=True,
)
opt_Qou = click.Option(
    ["-Qou", "--outflow", "Qou_ncf"],
    type=click.Path(),
    required=True,
)
opt_Qfi = click.Option(
    ["-Qfi", "--final_outflow", "Qfi_ncf"],
    type=click.Path(),
    required=True,
)
opt_Qob = click.Option(
    ["-Qob", "--observations", "Qob_ncf"],
    type=click.Path(),
    required=True,
)
opt_Qme = click.Option(
    ["-Qme", "--model_equivalent", "Qme_ncf"],
    type=click.Path(),
    required=True,
)
opt_lsm = click.Option(
    ["-lsm", "--land_surface_model", "lsm_ncf"],
    type=click.Path(),
    required=True,
)
opt_std = click.Option(
    ["-std", "--standard", "std_ncf"],
    type=click.Path(),
    required=True,
)

# -----------------------------------------------------------------------------
# Parquet files
# -----------------------------------------------------------------------------
opt_con = click.Option(
    ["-con", "--connectivity", "con_pqt"],
    type=click.Path(),
    required=True,
)
opt_kpr = click.Option(
    ["-kpr", "--k_parameter", "kpr_pqt"],
    type=click.Path(),
    required=True,
)
opt_xpr = click.Option(
    ["-xpr", "--x_parameter", "xpr_pqt"],
    type=click.Path(),
    required=True,
)
opt_bas = click.Option(
    ["-bas", "--basin", "bas_pqt"],
    type=click.Path(),
    required=True,
)
opt_obs = click.Option(
    ["-obs", "--observed_reaches", "obs_pqt"],
    type=click.Path(),
    required=True,
)
opt_crd = click.Option(
    ["-crd", "--coordinates", "crd_pqt"],
    type=click.Path(),
    required=True,
)
opt_cpl = click.Option(
    ["-cpl", "--coupling", "cpl_pqt"],
    type=click.Path(),
    required=True,
)
opt_scl = click.Option(
    ["-scl", "--scalar", "scl_pqt"],
    type=click.Path(),
    required=True,
)

# -----------------------------------------------------------------------------
# Placeholder files
# -----------------------------------------------------------------------------
opt_prv = {
    fmt: click.Option(
        ["-prv", "--previous", f"prv_{fmt}"],
        type=click.Path(),
        required=True,
    )
    for fmt in ("ncf", "pqt")
}
opt_now = {
    fmt: click.Option(
        ["-now", "--now", f"now_{fmt}"],
        type=click.Path(),
        required=True,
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
)

# -----------------------------------------------------------------------------
# Directories
# -----------------------------------------------------------------------------
opt_tgt = click.Option(
    ["-tgt", "--target_directory", "tgt_dir"],
    type=click.Path(),
    default=".",
    required=False,
)

# -----------------------------------------------------------------------------
# Scalar values
# -----------------------------------------------------------------------------
opt_dtO = click.Option(
    ["-dtO", "--time_step", "IS_dtO"],
    type=np.int32,
    required=True,
)
opt_frc = click.Option(
    ["-frc", "--fraction", "ZS_frc"],
    type=np.float64,
    required=True,
)
opt_max = click.Option(
    ["-max", "--maximum", "ZS_Qou_max"],
    type=float,
    required=True,
)
opt_rtl = click.Option(
    ["-rtl", "--relative_tolerance", "ZS_rtl"],
    type=np.float64,
    default=0.0,
    required=False,
)
opt_atl = click.Option(
    ["-atl", "--absolute_tolerance", "ZS_atl"],
    type=np.float64,
    default=0.0,
    required=False,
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
)
opt_mod = click.Option(
    ["-mod", "--model", "YS_mod"],
    type=str,
    required=True,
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
)
opt_bas_csv = click.Option(
    ["-bas", "--basin", "bas_csv"],
    type=click.Path(),
    required=False,
)
opt_kpr_csv = click.Option(
    ["-kpr", "--k_parameter", "kpr_csv"],
    type=click.Path(),
    required=False,
)
opt_xpr_csv = click.Option(
    ["-xpr", "--x_parameter", "xpr_csv"],
    type=click.Path(),
    required=False,
)
opt_crd_csv = click.Option(
    ["-crd", "--coordinates", "crd_csv"],
    type=click.Path(),
    required=False,
)
opt_cpl_csv = click.Option(
    ["-cpl", "--coupling", "cpl_csv"],
    type=click.Path(),
    required=False,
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
