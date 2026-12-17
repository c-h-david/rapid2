# *****************************************************************************
# __init__.py
# *****************************************************************************

# Purpose:
# Define the low-level base module namespace and export core building blocks.
# Author:
# Cedric H. David, 2026-2026


# *****************************************************************************
# Initialization
# *****************************************************************************

# -----------------------------------------------------------------------------
# Base API Facade
# -----------------------------------------------------------------------------
from rapid2.base.calc_GCt_vec import calc_GCt_vec
from rapid2.base.calc_Kal_mat import calc_Kal_mat
from rapid2.base.calc_MBy_sca import calc_MBy_sca
from rapid2.base.calc_Nmn_mat import calc_Nmn_mat
from rapid2.base.calc_scl_vec import calc_scl_vec
from rapid2.base.calc_tim_sca import calc_tim_sca
from rapid2.base.chck_bas import chck_bas
from rapid2.base.chck_cpl import chck_cpl
from rapid2.base.chck_Kal import chck_Kal
from rapid2.base.make_0bi_tbl import make_0bi_tbl
from rapid2.base.make_CCC_mat import make_CCC_mat
from rapid2.base.make_dQe_mat import make_dQe_mat
from rapid2.base.make_dQo_mat import make_dQo_mat
from rapid2.base.make_Msk_mat import make_Msk_mat
from rapid2.base.make_Net_mat import make_Net_mat
from rapid2.base.make_SA0_mat import make_SA0_mat
from rapid2.base.make_SAe_mat import make_SAe_mat
from rapid2.base.make_Sel_mat import make_Sel_mat
from rapid2.base.prep_Qex_ncf import prep_Qex_ncf
from rapid2.base.prep_Qfi_ncf import prep_Qfi_ncf
from rapid2.base.prep_Qou_ncf import prep_Qou_ncf
from rapid2.base.prep_skl_ncf import prep_skl_ncf
from rapid2.base.read_con_vec import read_con_vec
from rapid2.base.read_cpl_vec import read_cpl_vec
from rapid2.base.read_crd_vec import read_crd_vec
from rapid2.base.read_err_vec import read_err_vec
from rapid2.base.read_kpr_vec import read_kpr_vec
from rapid2.base.read_nml_tbl import read_nml_tbl
from rapid2.base.read_riv_vec import read_riv_vec
from rapid2.base.read_std_vec import read_std_vec
from rapid2.base.read_sts_vec import read_sts_vec
from rapid2.base.read_xpr_vec import read_xpr_vec
from rapid2.base.updt_Mus_Qou import updt_Mus_Qou

# -----------------------------------------------------------------------------
# Explicit Public Interface
# -----------------------------------------------------------------------------
__all__ = [
    "calc_GCt_vec",
    "calc_Kal_mat",
    "calc_MBy_sca",
    "calc_Nmn_mat",
    "calc_scl_vec",
    "calc_tim_sca",
    "chck_bas",
    "chck_cpl",
    "chck_Kal",
    "make_0bi_tbl",
    "make_CCC_mat",
    "make_dQe_mat",
    "make_dQo_mat",
    "make_Msk_mat",
    "make_Net_mat",
    "make_SA0_mat",
    "make_SAe_mat",
    "make_Sel_mat",
    "prep_Qex_ncf",
    "prep_Qfi_ncf",
    "prep_Qou_ncf",
    "prep_skl_ncf",
    "read_con_vec",
    "read_cpl_vec",
    "read_crd_vec",
    "read_err_vec",
    "read_kpr_vec",
    "read_nml_tbl",
    "read_riv_vec",
    "read_std_vec",
    "read_sts_vec",
    "read_xpr_vec",
    "updt_Mus_Qou",
]


# *****************************************************************************
# End
# *****************************************************************************
