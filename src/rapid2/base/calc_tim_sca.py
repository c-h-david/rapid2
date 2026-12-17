#!/usr/bin/env python3
# *****************************************************************************
# make_tim_sca.py
# *****************************************************************************

# Author:
# Cedric H. David, 2026-2026


# *****************************************************************************
# Import Python modules
# *****************************************************************************
import calendar
from datetime import datetime


# *****************************************************************************
# Parse ISO-8601 time interval into start and end dates
# *****************************************************************************
def make_tim_sca(YS_tim_iso: str) -> tuple[str, str]:
    """Parse an ISO-8601 time string into inclusive start and end dates.

    Accepts a year ('YYYY'), a month ('YYYY-MM'), or an explicit date interval
    ('YYYY-MM-DD/YYYY-MM-DD') and returns the corresponding inclusive start
    and end dates formatted as 'YYYY-MM-DD'.

    Parameters
    ----------
    YS_tim_iso : str
        Time period formatted as 'YYYY', 'YYYY-MM', or 'YYYY-MM-DD/YYYY-MM-DD'.

    Returns
    -------
    YS_tim_beg : str
        Inclusive start date formatted as 'YYYY-MM-DD'.
    YS_tim_end : str
        Inclusive end date formatted as 'YYYY-MM-DD'.

    Examples
    --------
    >>> make_tim_sca("2023")
    ('2023-01-01', '2023-12-31')
    >>> make_tim_sca("2024-02")
    ('2024-02-01', '2024-02-29')
    >>> make_tim_sca("2023-05-01/2023-05-10")
    ('2023-05-01', '2023-05-10')
    >>> make_tim_sca("2023-13")  # doctest: +NORMALIZE_WHITESPACE
    Traceback (most recent call last):
    ValueError: Invalid time format: 2023-13.
    Use YYYY, YYYY-MM, or YYYY-MM-DD/YYYY-MM-DD
    """

    # -------------------------------------------------------------------------
    # Parse explicit date interval (YYYY-MM-DD/YYYY-MM-DD)
    # -------------------------------------------------------------------------
    if "/" in YS_tim_iso:
        YS_tim_beg, YS_tim_end = YS_tim_iso.split("/", 1)
        try:
            datetime.strptime(YS_tim_beg, "%Y-%m-%d")
            datetime.strptime(YS_tim_end, "%Y-%m-%d")
        except ValueError as err:
            raise ValueError(
                f"Invalid time format: {YS_tim_iso}. "
                "Use YYYY, YYYY-MM, or YYYY-MM-DD/YYYY-MM-DD"
            ) from err

        if YS_tim_beg > YS_tim_end:
            raise ValueError(
                f"Start date ({YS_tim_beg}) is after end date ({YS_tim_end})"
            )

    # -------------------------------------------------------------------------
    # Parse full year (YYYY)
    # -------------------------------------------------------------------------
    elif len(YS_tim_iso) == 4 and YS_tim_iso.isdigit():
        YS_tim_beg = f"{YS_tim_iso}-01-01"
        YS_tim_end = f"{YS_tim_iso}-12-31"

    # -------------------------------------------------------------------------
    # Parse full month (YYYY-MM)
    # -------------------------------------------------------------------------
    elif len(YS_tim_iso) == 7:
        try:
            datetime.strptime(YS_tim_iso, "%Y-%m")
        except ValueError as err:
            raise ValueError(
                f"Invalid time format: {YS_tim_iso}. "
                "Use YYYY, YYYY-MM, or YYYY-MM-DD/YYYY-MM-DD"
            ) from err

        IS_tim_max = calendar.monthrange(
            int(YS_tim_iso[:4]), int(YS_tim_iso[5:7])
        )[1]
        YS_tim_beg = f"{YS_tim_iso}-01"
        YS_tim_end = f"{YS_tim_iso}-{IS_tim_max:02d}"

    # -------------------------------------------------------------------------
    # Reject unrecognized formats
    # -------------------------------------------------------------------------
    else:
        raise ValueError(
            f"Invalid time format: {YS_tim_iso}. "
            "Use YYYY, YYYY-MM, or YYYY-MM-DD/YYYY-MM-DD"
        )

    return YS_tim_beg, YS_tim_end


# *****************************************************************************
# End
# *****************************************************************************
