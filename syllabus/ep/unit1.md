# EP — Unit 1: Acoustics, Ultrasonics & Noise Control (Doors 1–20)

## 1. Sound Waves & Acoustic Basics
- **Wave Relation:** $v = f\lambda$, where $v$ is speed of sound, $f$ is frequency, and $\lambda$ is wavelength.
- **Sound Intensity ($I$):** Average acoustic power transmitted per unit area normal to propagation, $I = \frac{p_{\text{rms}}^2}{\rho c}$ ($\text{W/m}^2$).
- **Sound Intensity Level (SIL):** $\beta = 10 \log_{10}\!\left(\frac{I}{I_0}\right)$ (dB), with reference $I_0 = 10^{-12}\ \text{W/m}^2$.
- **Inverse-Square Law:** In a free field from a point source, $I \propto \frac{1}{r^2}$ (a 6 dB drop per doubling of distance).

## 2. Reverberation & Sabine's Formula
- **Reverberation:** Persistence of sound in an enclosed space after the source stops, caused by multiple reflections.
- **Reverberation Time ($T_{60}$):** Time required for sound energy density to decay by $60\text{ dB}$ (to $10^{-6}$ of its initial value).
- **Sabine's Formula:** $T = \frac{0.161\,V}{A} = \frac{0.161\,V}{\sum \alpha_i S_i}$, where $V$ is room volume ($\text{m}^3$), $\alpha_i$ is absorption coefficient, and $S_i$ is surface area ($\text{m}^2$).
- **Eyring Modification:** Replaces $-\ln(1 - \bar{\alpha})$ for high-absorption rooms where Sabine slightly overpredicts $T$.

## 3. Architectural Acoustics & Defects
- **Echoes:** Distinct delayed reflections arriving $\gtrsim 50\text{–}100\text{ ms}$ after direct sound.
- **Flutter Echo:** Rapid repeated reflections between parallel hard surfaces.
- **Focusing & Dead Spots:** Concave curved walls concentrate energy at focal zones and starve other seats.
- **Design Fixes:** Splayed/angled walls, porous absorbers, Helmholtz resonators, and bass traps.

## 4. Ultrasonics Fundamentals
- **Frequency Range:** Mechanical longitudinal waves with $f > 20\text{ kHz}$ (typically $20\text{ kHz}$ to several hundred MHz).
- **Acoustic Impedance ($Z$):** $Z = \rho c$; reflection at a boundary depends on impedance mismatch, governing NDT sensitivity.
- **Cavitation:** Rapid formation and violent collapse of vapor bubbles in liquids under intense ultrasonic pressure cycles.

## 5. Ultrasonic Generation & Detection
- **Magnetostriction Oscillator:** Uses ferromagnetic cores (Ni, ferrites) that change length under magnetic fields; suited for high-power low/mid ultrasonics ($f_r = \frac{1}{2l}\sqrt{\frac{E}{\rho}}$).
- **Piezoelectric Oscillator:** Uses quartz or PZT crystals generating electric charge under mechanical stress (inverse effect drives resonance); supports higher frequencies and tighter stability.
- **Detection Methods:** Thermal (bolometer), optical (acoustic grating), and piezoelectric receiver probes.

## 6. Applications & Noise Control
- **Industrial & Medical:** Non-destructive testing (flaw detection, thickness gauges), ultrasonic cleaning, emulsification, and diagnostic imaging.
- **Noise Pollution & Attenuation:** Barriers, enclosures, vibration isolation mounts, and active/passive damping reduce exposure.