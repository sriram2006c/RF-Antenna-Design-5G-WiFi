"""2.4 GHz Parabolic Reflector Antenna geometry & RF link budget calculator."""

from dataclasses import dataclass
import math

SPEED_OF_LIGHT = 299_792_458.0


@dataclass(frozen=True)
class ParabolicReflectorSpec:
    """Design parameters for a prime-focus parabolic reflector antenna."""

    frequency_hz: float = 2.45e9
    diameter_m: float = 0.60
    focal_ratio: float = 0.40
    aperture_efficiency: float = 0.55

    @property
    def wavelength_m(self) -> float:
        return SPEED_OF_LIGHT / self.frequency_hz

    @property
    def focal_length_m(self) -> float:
        return self.focal_ratio * self.diameter_m

    @property
    def dish_depth_m(self) -> float:
        return (self.diameter_m ** 2) / (16.0 * self.focal_length_m)

    @property
    def gain_linear(self) -> float:
        return self.aperture_efficiency * ((math.pi * self.diameter_m / self.wavelength_m) ** 2)

    @property
    def gain_dbi(self) -> float:
        return 10.0 * math.log10(self.gain_linear)

    @property
    def hpbw_deg(self) -> float:
        return 70.0 * (self.wavelength_m / self.diameter_m)


def s11_db_to_vswr(s11_db: float) -> float:
    """Convert return loss S11 (dB, <= 0) to Voltage Standing Wave Ratio."""
    if s11_db > 0:
        raise ValueError("Passive antenna S11 in dB must be <= 0.")
    gamma = 10.0 ** (s11_db / 20.0)
    if gamma >= 1.0:
        return math.inf
    return (1.0 + gamma) / (1.0 - gamma)


def friis_received_power_dbm(
    tx_power_dbm: float,
    tx_gain_dbi: float,
    rx_gain_dbi: float,
    distance_m: float,
    frequency_hz: float = 2.45e9,
) -> float:
    """Compute received power (dBm) under Friis free-space propagation."""
    if distance_m <= 0:
        raise ValueError("Distance must be positive.")
    wavelength = SPEED_OF_LIGHT / frequency_hz
    fspl_db = 20.0 * math.log10((4.0 * math.pi * distance_m) / wavelength)
    return tx_power_dbm + tx_gain_dbi + rx_gain_dbi - fspl_db


if __name__ == "__main__":
    dish = ParabolicReflectorSpec()
    print("=== 2.45 GHz Parabolic Reflector Design Summary ===")
    print(f"Diameter (D)        : {dish.diameter_m * 1e3:.1f} mm")
    print(f"Focal length (f)    : {dish.focal_length_m * 1e3:.1f} mm (f/D = {dish.focal_ratio:.2f})")
    print(f"Dish depth          : {dish.dish_depth_m * 1e3:.2f} mm")
    print(f"Wavelength (lambda) : {dish.wavelength_m * 1e3:.2f} mm")
    print(f"Estimated Gain      : {dish.gain_dbi:.2f} dBi (eta = {dish.aperture_efficiency:.0%})")
    print(f"3-dB Beamwidth      : {dish.hpbw_deg:.2f} deg")
    print(f"VSWR @ S11=-15 dB   : {s11_db_to_vswr(-15.0):.2f}:1")
    rx_dbm = friis_received_power_dbm(20.0, dish.gain_dbi, 2.15, 1000.0, dish.frequency_hz)
    print(f"Rx Power @ 1 km     : {rx_dbm:.2f} dBm (Tx=20 dBm, Rx=2.15 dBi dipole)")
