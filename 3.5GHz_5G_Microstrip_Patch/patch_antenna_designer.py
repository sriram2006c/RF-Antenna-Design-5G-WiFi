"""Analytical transmission-line synthesis for a 3.5 GHz 5G microstrip patch antenna."""

from dataclasses import dataclass
import math

SPEED_OF_LIGHT = 299_792_458.0


@dataclass(frozen=True)
class Substrate:
    """Dielectric substrate properties."""

    name: str
    er: float
    height_mm: float
    loss_tangent: float


FR4 = Substrate(name="FR-4", er=4.4, height_mm=1.6, loss_tangent=0.02)
ROGERS_RO4350B = Substrate(name="Rogers RO4350B", er=3.66, height_mm=1.524, loss_tangent=0.0037)


@dataclass(frozen=True)
class PatchDimensions:
    """Computed rectangular patch antenna geometry and RF estimates."""

    substrate: str
    frequency_ghz: float
    width_mm: float
    length_mm: float
    effective_er: float
    inset_feed_mm: float
    edge_impedance_ohm: float
    ground_min_width_mm: float
    ground_min_length_mm: float
    approx_directivity_dbi: float


def design_rectangular_patch(
    frequency_hz: float = 3.5e9,
    substrate: Substrate = ROGERS_RO4350B,
    target_z0_ohm: float = 50.0,
) -> PatchDimensions:
    """Synthesize rectangular microstrip patch dimensions using the transmission-line model."""
    h_m = substrate.height_mm * 1e-3
    er = substrate.er
    lam0 = SPEED_OF_LIGHT / frequency_hz
    k0 = 2.0 * math.pi / lam0

    # Patch width W
    width_m = (SPEED_OF_LIGHT / (2.0 * frequency_hz)) * math.sqrt(2.0 / (er + 1.0))

    # Effective permittivity
    e_reff = (er + 1.0) / 2.0 + ((er - 1.0) / 2.0) * ((1.0 + 12.0 * h_m / width_m) ** -0.5)

    # Fringing length extension delta_L
    wh = width_m / h_m
    delta_l_m = h_m * 0.412 * ((e_reff + 0.3) * (wh + 0.264)) / ((e_reff - 0.258) * (wh + 0.8))

    # Physical patch length L
    l_eff_m = SPEED_OF_LIGHT / (2.0 * frequency_hz * math.sqrt(e_reff))
    length_m = l_eff_m - 2.0 * delta_l_m

    # Edge radiation conductance G1 and input resistance Rin(0)
    g1 = (width_m / (120.0 * lam0)) * (1.0 - ((k0 * h_m) ** 2) / 24.0)
    rin_edge = 1.0 / (2.0 * g1)

    # Inset feed depth y0 for target Z0
    ratio = min(max(target_z0_ohm / rin_edge, 0.0), 1.0)
    inset_m = (length_m / math.pi) * math.acos(math.sqrt(ratio))

    # Ground plane minimum guidelines: L + 6h, W + 6h
    gnd_w_mm = (width_m + 6.0 * h_m) * 1e3
    gnd_l_mm = (length_m + 6.0 * h_m) * 1e3

    # Approximate broadside directivity (two-slot model estimate ~6.5 dBi)
    d_lin = 4.0 * ((width_m / lam0) ** 2) * (1.0 if width_m > lam0 / 2.0 else 1.2)
    directivity_dbi = max(6.2, 10.0 * math.log10(max(d_lin, 4.2)))

    return PatchDimensions(
        substrate=substrate.name,
        frequency_ghz=frequency_hz / 1e9,
        width_mm=width_m * 1e3,
        length_mm=length_m * 1e3,
        effective_er=e_reff,
        inset_feed_mm=inset_m * 1e3,
        edge_impedance_ohm=rin_edge,
        ground_min_width_mm=gnd_w_mm,
        ground_min_length_mm=gnd_l_mm,
        approx_directivity_dbi=directivity_dbi,
    )


if __name__ == "__main__":
    for sub in (ROGERS_RO4350B, FR4):
        d = design_rectangular_patch(3.5e9, sub)
        print(f"=== 3.5 GHz 5G Patch Antenna ({d.substrate}) ===")
        print(f"Patch Width (W)       : {d.width_mm:.2f} mm")
        print(f"Patch Length (L)      : {d.length_mm:.2f} mm")
        print(f"Effective eps_r       : {d.effective_er:.3f}")
        print(f"Edge Impedance Rin(0) : {d.edge_impedance_ohm:.1f} ohm")
        print(f"50-ohm Inset (y0)     : {d.inset_feed_mm:.2f} mm")
        print(f"Min Ground Plane      : {d.ground_min_width_mm:.1f} x {d.ground_min_length_mm:.1f} mm")
        print()
