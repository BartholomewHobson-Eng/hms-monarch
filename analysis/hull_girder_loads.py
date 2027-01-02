"""
Wave-induced hull girder bending moments for the Leander Class / HMS Monarch.

Reconstruction of the MATLAB calculation behind Figure 13 of the HMS Monarch
Final Design Report (2024), using the IACS Unified Requirement S11
(Longitudinal Strength Standard) formulae (referenced in Introduction to Naval Architecture):

    Hogging:  Mw(+) = +190 * M * C * L^2 * B * Cb          * 1e-3   [kNm]
    Sagging:  Mw(-) = -110 * M * C * L^2 * B * (Cb + 0.7)  * 1e-3   [kNm]

    C  = 10.75 - ((300 - L) / 100) ** 1.5      for 90 <= L <= 300 m
    Cb = block coefficient, not to be taken less than 0.6
    M  = distribution factor: 0 at the aft end, rising linearly to 1.0 at 0.4L,
         1.0 from 0.4L to 0.65L, falling linearly to 0 at the forward end.

Run:  python hull_girder_loads.py
"""

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Ship particulars (Report Table 7)
# ---------------------------------------------------------------------------
L = 113.4              # length, m (length overall used as rule length)
B = 13.1               # moulded breadth, m
T_MIN, T_MAX = 4.5, 5.8  # draught range, m
DISPLACEMENT = 2930.0  # fully laden displacement, tonnes
RHO_SEAWATER = 1.025   # seawater density, t/m^3

CB_RULE_MINIMUM = 0.6  # IACS UR S11: Cb not to be taken less than 0.6


def block_coefficient(displacement_t, length, breadth, draught, rho=RHO_SEAWATER):
    """Cb = displaced volume / (L * B * T)."""
    volume = displacement_t / rho
    return volume / (length * breadth * draught)


def wave_coefficient(length):
    """IACS UR S11 wave coefficient C (valid for 90 <= L <= 300 m)."""
    if not 90 <= length <= 300:
        raise ValueError("This form of C is only valid for 90 <= L <= 300 m")
    return 10.75 - ((300 - length) / 100) ** 1.5


def distribution_factor(x, length):
    """IACS UR S11 distribution factor M along the length (x from aft end)."""
    xi = x / length
    return np.interp(xi, [0.0, 0.40, 0.65, 1.0], [0.0, 1.0, 1.0, 0.0])


def wave_bending_moments(x, length, breadth, cb):
    """Hogging (+) and sagging (-) wave bending moments in kNm."""
    c = wave_coefficient(length)
    m = distribution_factor(x, length)
    hog = 190 * m * c * length**2 * breadth * cb * 1e-3
    sag = -110 * m * c * length**2 * breadth * (cb + 0.7) * 1e-3
    return hog, sag


def equivalent_central_point_load(max_moment_knm, length):
    """
    Point load P (kN) at midspan of a simply supported beam that gives the
    same peak bending moment: M_max = P * L / 4  ->  P = 4 * M_max / L.
    """
    return 4 * max_moment_knm / length


def main():
    # --- Block coefficient: what the particulars give vs what the rule uses
    cb_deep = block_coefficient(DISPLACEMENT, L, B, T_MAX)
    cb_light = block_coefficient(DISPLACEMENT, L, B, T_MIN)
    cb_used = max(cb_deep, CB_RULE_MINIMUM)

    c = wave_coefficient(L)
    x = np.linspace(0, L, 1001)
    hog, sag = wave_bending_moments(x, L, B, cb_used)

    hog_max = hog.max()
    sag_max = sag.min()
    p_hog = equivalent_central_point_load(hog_max, L)
    p_sag = equivalent_central_point_load(abs(sag_max), L)

    print("HMS Monarch / Leander Class - wave bending moments (IACS UR S11)")
    print("-" * 66)
    print(f"Length L                      {L:10.1f} m")
    print(f"Breadth B                     {B:10.1f} m")
    print(f"Cb at {T_MAX} m draught (seawater)  {cb_deep:10.3f}")
    print(f"Cb at {T_MIN} m draught (seawater)  {cb_light:10.3f}")
    print(f"Cb used in rule formulae      {cb_used:10.3f}  (UR S11 minimum 0.6)")
    print(f"Wave coefficient C            {c:10.3f}")
    print(f"Peak hogging moment           {hog_max:10,.0f} kNm")
    print(f"Peak sagging moment           {sag_max:10,.0f} kNm")
    print(f"Plateau from                  {0.40 * L:10.2f} m to {0.65 * L:.2f} m")
    print(f"Equivalent midship point load (simply supported, P = 4M/L):")
    print(f"    hogging                   {p_hog:10,.0f} kN")
    print(f"    sagging                   {p_sag:10,.0f} kN")

    # --- Plot in the same layout as Report Figure 13
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 6.5), sharex=True)

    ax1.plot(x, hog, color="tab:blue", linewidth=2)
    ax1.set_title("Hogging moment along the length")
    ax1.set_ylabel("Hogging moment (kNm)")

    ax2.plot(x, sag, color="tab:red", linewidth=2)
    ax2.set_title("Sagging moment along the length")
    ax2.set_ylabel("Sagging moment (kNm)")
    ax2.set_xlabel("Distance from aft end (m)")

    for ax in (ax1, ax2):
        ax.axvspan(0.40 * L, 0.65 * L, color="0.9", zorder=0)
        ax.grid(True, alpha=0.3)
        ax.ticklabel_format(axis="y", style="sci", scilimits=(0, 0))
        ax.set_xlim(0, L)

    fig.suptitle(f"Wave bending moments, IACS UR S11 (L = {L} m, B = {B} m, Cb = {cb_used})")
    fig.tight_layout()
    fig.savefig("hull_girder_loads.png", dpi=150)
    print("\nSaved plot: hull_girder_loads.png")


if __name__ == "__main__":
    main()
