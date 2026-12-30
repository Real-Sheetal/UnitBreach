# EEE — Unit 3: Semiconductor Diodes & Rectifier Circuits (Doors 41–60)

## 1. Semiconductor Fundamentals
- **Intrinsic vs. Extrinsic:** Pure semiconductors (Si, Ge) are intrinsic; doping introduces n-type (donor electrons, majority carriers) or p-type (acceptor holes, majority carriers).
- **Mass-Action Law:** In thermal equilibrium, $n \cdot p = n_i^2$.
- **Drift & Diffusion Currents:** Drift arises from electric field ($\mu_n, \mu_p$); diffusion arises from carrier concentration gradients ($\nabla n, \nabla p$).

## 2. PN Junction Diode Operation
- **Depletion Region & Barrier Potential:** Recombination near the junction forms a space-charge region ($\approx 0.7\text{ V}$ for Si, $\approx 0.3\text{ V}$ for Ge at room temperature).
- **Biasing:** Forward bias narrows the depletion layer and lowers barrier height; reverse bias widens it and leaves only small leakage/saturation current.
- **Shockley Diode Equation:** $I_D = I_S \left(e^{V_D / (n V_T)} - 1\right)$, where $V_T = \frac{kT}{q} \approx 26\text{ mV}$ at $300\text{ K}$ and $n$ is ideality factor ($1\text{–}2$).

## 3. Diode Models & Breakdown
- **Ideal vs. Practical Models:** Constant-voltage-drop model ($V_\gamma$) and piecewise-linear model ($V_\gamma + I_D r_f$).
- **Zener vs. Avalanche Breakdown:** Zener breakdown dominates at heavy doping and low reverse voltages ($< 5\text{–}6\text{ V}$) via quantum tunneling; avalanche breakdown dominates at lighter doping and higher voltages via impact ionization.
- **Voltage Regulation:** Zener diode operates in the reverse breakdown region with a series current-limiting resistor to hold load voltage nearly constant.

## 4. Half-Wave Rectifier (HWR)
- **Operation:** Passes only one half-cycle of the AC input; blocks the opposite half.
- **Key Metrics (ideal, resistive load):** $V_{\text{dc}} = \frac{V_m}{\pi}$, $I_{\text{dc}} = \frac{I_m}{\pi}$, $V_{\text{rms}} = \frac{V_m}{2}$, ripple factor $\gamma \approx 1.21$, rectification efficiency $\eta_{\max} \approx 40.6\%$, $\text{PIV} = V_m$.

## 5. Full-Wave Rectifier (FWR)
- **Center-Tapped vs. Bridge:** Center-tapped uses 2 diodes and requires a tapped secondary ($\text{PIV} = 2V_m - V_\gamma$); bridge uses 4 diodes with no center tap ($\text{PIV} = V_m - V_\gamma$).
- **Key Metrics (ideal, resistive load):** $V_{\text{dc}} = \frac{2V_m}{\pi}$, $I_{\text{dc}} = \frac{2I_m}{\pi}$, $V_{\text{rms}} = \frac{V_m}{\sqrt{2}}$, ripple factor $\gamma \approx 0.48$, fundamental ripple frequency is $2f$ (twice line frequency), efficiency $\eta_{\max} \approx 81.2\%$.

## 6. Filters & Ripple Reduction
- **Capacitor Filter:** Smooths rectifier output by charging near peak and discharging through the load; smaller $R_L C$ time constant increases ripple.
- **Ripple Factor ($\gamma$):** $\gamma = \frac{V_{r,\text{rms}}}{V_{\text{dc}}} = \sqrt{\left(\frac{V_{\text{rms}}}{V_{\text{dc}}}\right)^2 - 1}$.
- **LC / $\pi$-Section Filters:** Add inductive reactance to further suppress AC ripple harmonics before the regulator stage.

## 7. Clippers & Clampers
- **Clippers (Limiters):** Diode-resistor networks that slice portions of a waveform above or below reference levels (series or shunt).
- **Clampers (DC Restorers):** Diode-capacitor-resistor circuits that shift the entire AC waveform vertically without changing peak-to-peak amplitude.