# EP — Unit 4: Lasers & Fiber Optics (Doors 61–80)

## 1. Radiation–Matter Interactions
- **Absorption:** Atom in lower state $E_1$ absorbs photon $h\nu = E_2 - E_1$ and moves to $E_2$.
- **Spontaneous Emission:** Excited atom decays randomly with phase-incoherent photon emission (dominates ordinary lamps).
- **Stimulated Emission:** Incident photon of energy $E_2 - E_1$ triggers emission of an identical photon (same frequency, phase, polarization, and direction) — basis of LASER amplification.
- **Einstein Relations:** $\frac{B_{21}}{B_{12}} = 1$ (for non-degenerate levels); $\frac{A_{21}}{B_{21}} = \frac{8\pi h \nu^3}{c^3}$.

## 2. Population Inversion & Laser Architecture
- **Population Inversion:** Achieving $N_2 > N_1$ via optical, electrical, or chemical pumping so stimulated emission beats absorption.
- **Metastable State:** Long-lived excited state ($\sim 10^{-3}\text{ s}$ vs. $\sim 10^{-8}\text{ s}$ for ordinary levels) that accumulates population.
- **Optical Resonator:** Two mirrors (one partially transmitting) provide positive feedback and mode selection; 3-level vs. 4-level pumping schemes.

## 3. Representative Laser Systems
- **Ruby Laser:** Solid-state 3-level system ($\text{Cr}^{3+}$ in $\text{Al}_2\text{O}_3$), flash-lamp pumped, pulsed red output at $694.3\text{ nm}$.
- **He–Ne Laser:** Gas 4-level system, electrical discharge pumping, continuous-wave output typically at $632.8\text{ nm}$ (better beam coherence/monochromaticity than ruby).
- **Semiconductor Laser Diode:** Direct-bandgap p–n junction under strong forward bias; compact, high-efficiency source for telecom and optical drives.

## 4. Optical Fiber Structure & Total Internal Reflection
- **Core & Cladding:** High-index core ($n_1$) surrounded by lower-index cladding ($n_2 < n_1$) to guide light by Total Internal Reflection (TIR) and minimize surface scattering.
- **Critical Angle:** $\sin\theta_c = \frac{n_2}{n_1}$.

## 5. Acceptance Angle, Numerical Aperture & Modes
- **Acceptance Angle ($\theta_a$):** Maximum incident launch angle at the fiber end that still satisfies TIR at the core–cladding interface.
- **Numerical Aperture (NA):** $\text{NA} = n_0 \sin\theta_a = \sqrt{n_1^2 - n_2^2}$ (light-gathering capacity; $n_0 = 1$ for air).
- **V-Number (Normalized Frequency):** $V = \frac{2\pi a}{\lambda}\sqrt{n_1^2 - n_2^2}$ (core radius $a$). Single-mode operation requires $V < 2.405$.
- **Fiber Types:** Step-index single-mode (minimal modal dispersion, long haul), step-index multimode, and graded-index multimode (parabolic index profile equalizes ray transit times).

## 6. Losses & Applications
- **Attenuation:** Absorption, Rayleigh scattering ($\propto \lambda^{-4}$), and bending losses (dB/km).
- **Dispersion:** Modal, chromatic (material + waveguide), limiting bit rate $\times$ distance product.