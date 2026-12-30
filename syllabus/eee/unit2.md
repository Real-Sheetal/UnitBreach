# EEE — Unit 2: Magnetic Circuits & Electromagnetic Induction (Doors 21–40)

## 1. Magnetic Field Quantities
- **Magnetic Flux ($\Phi$):** Total magnetic field lines passing through a surface (webers, Wb).
- **Magnetic Flux Density ($B$):** Flux per unit normal area, $B = \frac{\Phi}{A}$ (teslas, T or $\text{Wb/m}^2$).
- **Magnetic Field Intensity ($H$):** Magnetizing force per unit length, $H = \frac{NI}{l}$ (A/m).
- **Permeability:** $\mu = \mu_0 \mu_r$, where $\mu_0 = 4\pi \times 10^{-7}\ \text{H/m}$ and $\mu_r$ is relative permeability.

## 2. Magnetic Circuits & Ohm's Law Analogy
- **Magnetomotive Force (MMF):** $\mathcal{F} = NI$ (ampere-turns, AT).
- **Reluctance ($\mathcal{R}$):** Opposition to magnetic flux, $\mathcal{R} = \frac{l}{\mu_0 \mu_r A}$ (AT/Wb).
- **Circuit Relation:** $\Phi = \frac{\mathcal{F}}{\mathcal{R}} = \frac{NI}{\mathcal{R}}$.
- **Permeance ($\mathcal{P}$):** Reciprocal of reluctance, $\mathcal{P} = \frac{1}{\mathcal{R}}$.

## 3. Series & Parallel Magnetic Circuits
- **Series Paths:** Total MMF equals the sum of MMF drops ($\mathcal{F}_{\text{total}} = \sum \Phi \mathcal{R}_k$), analogous to KVL.
- **Air Gaps:** Even a small air gap sharply increases total reluctance because $\mu_r = 1$ for air.
- **Fringing:** Slight outward bulging of flux at air-gap edges, reducing effective flux density slightly.
- **Leakage & Leakage Factor:** Flux not crossing the intended path is leakage flux ($\Phi_l$); $\lambda = \frac{\Phi_{\text{total}}}{\Phi_{\text{useful}}} > 1$.

## 4. B–H Curve, Hysteresis & Eddy Currents
- **B–H (Magnetization) Curve:** Plots $B$ vs. $H$; shows initial rise, knee/saturation region, retentivity (residual flux $B_r$), and coercivity ($H_c$).
- **Hysteresis Loss:** Energy lost per cycle due to domain reversal, proportional to loop area: $P_h = k_h f B_m^{1.6} V$ (Steinmetz approximation).
- **Eddy Current Loss:** Circulating currents induced inside conducting cores: $P_e = k_e f^2 B_m^2 t^2 V$. Laminated cores reduce $P_e$ by shrinking thickness $t$.

## 5. Electromagnetic Induction Laws
- **Faraday's Law:** Induced EMF equals the negative rate of change of flux linkage, $e = -N \frac{d\Phi}{dt}$.
- **Lenz's Law:** Polarity of induced EMF opposes the change in flux that produced it (conservation of energy).
- **Dynamically Induced EMF:** Conductor cutting flux: $e = Blv \sin\theta$.
- **Statically Induced EMF:** Time-varying flux linking a stationary coil (transformer action).

## 6. Self & Mutual Inductance
- **Self-Inductance ($L$):** $L = \frac{N\Phi}{I} = \frac{N^2}{\mathcal{R}}$ (henrys, H); $v = L\frac{di}{dt}$.
- **Mutual Inductance ($M$):** Flux linkage in coil 2 due to current in coil 1, $M = \frac{N_2 \Phi_{21}}{I_1}$.
- **Coupling Coefficient ($k$):** $k = \frac{M}{\sqrt{L_1 L_2}}$, with $0 \le k \le 1$.
- **Coupled Coils:** Series aiding: $L_{\text{eq}} = L_1 + L_2 + 2M$; series opposing: $L_{\text{eq}} = L_1 + L_2 - 2M$.

## 7. Energy Stored in a Magnetic Field
- **Stored Energy:** $W = \frac{1}{2} L I^2$ (joules, J).
- **Energy Density:** $u = \frac{1}{2} B H = \frac{B^2}{2\mu}$ ($\text{J/m}^3$).