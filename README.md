# RF & Antenna Design — 3.5 GHz 5G Patch & 2.4 GHz Parabolic Reflector

RF engineering designs, Ansys HFSS automation scripts, and analytical antenna synthesis tools targeting **2.4 GHz Wi-Fi directional links** and **3.5 GHz (n78) 5G indoor access points**.

---

## 1. 2.4 GHz Parabolic Reflector Antenna (Ansys HFSS + Link Budget)

Located in [`2.4GHz_Parabolic_Reflector/`](2.4GHz_Parabolic_Reflector/):
- **HFSS Automation Script**: [`hfss_parabolic_reflector_2400mhz.py`](2.4GHz_Parabolic_Reflector/hfss_parabolic_reflector_2400mhz.py) — Ansys Electronics Desktop (AEDT) IronPython script that builds a parametric **600 mm parabolic dish** (`f/D = 0.4`, focal length `240 mm`, dish depth `93.75 mm`), `50 Ω` half-wave dipole feed at the focal point, radiation airbox, `2.45 GHz` solution setup, `2.3–2.6 GHz` frequency sweep, and 3D far-field sphere.
- **Link Budget & Geometry Analyzer**: [`reflector_link_budget.py`](2.4GHz_Parabolic_Reflector/reflector_link_budget.py) — Computes aperture gain, half-power beamwidth (HPBW), `S11 ↔ VSWR` conversion, and Friis free-space path loss.

| Parameter | Specification |
|---|---|
| Operating Frequency | 2.40 – 2.4835 GHz (Center: 2.45 GHz) |
| Dish Diameter ($D$) | 600 mm |
| Focal Ratio ($f/D$) | 0.40 ($f = 240\text{ mm}$, Depth $= 93.75\text{ mm}$) |
| Feed Element | Tuned $\lambda/2$ Dipole ($L = 56\text{ mm}$, $50\ \Omega$ Lumped Port) |

---

## 2. Compact 3.5 GHz 5G Microstrip Patch Antenna (n78 Band)

Located in [`3.5GHz_5G_Microstrip_Patch/`](3.5GHz_5G_Microstrip_Patch/):
- **Transmission-Line Synthesizer**: [`patch_antenna_designer.py`](3.5GHz_5G_Microstrip_Patch/patch_antenna_designer.py) — Computes physical patch width ($W$), effective dielectric constant ($\varepsilon_{\text{reff}}$), fringing extension ($\Delta L$), resonant length ($L$), edge radiation resistance ($R_{\text{in}}(0)$), and $50\ \Omega$ inset-feed depth ($y_0$) for **Rogers RO4350B** and **FR-4** substrates at `3.5 GHz`.

---

## Quick Start & Verification

```bash
# Run analytical RF calculators
python 2.4GHz_Parabolic_Reflector/reflector_link_budget.py
python 3.5GHz_5G_Microstrip_Patch/patch_antenna_designer.py

# Run unit tests
python -m unittest discover -s tests -v
```

### Running the HFSS Script
1. Open **Ansys Electronics Desktop (AEDT)**.
2. Go to **Tools → Run Script...** and select `2.4GHz_Parabolic_Reflector/hfss_parabolic_reflector_2400mhz.py`.
3. Run **HFSS → Validation Check**, then **Analyze All** to inspect `S11`, `VSWR`, and 3D `RealizedGainTotal`.

---

## Development Note
Antenna specifications (`2.4 GHz` parabolic reflector `D=600 mm, f/D=0.4` and `3.5 GHz` 5G microstrip patch) were defined by **Sriram C.**; the Ansys HFSS AEDT automation script and Python analytical calculators were generated and verified using **AI-assisted prototyping**.
