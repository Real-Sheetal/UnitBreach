# EEE — Unit 4: AC Circuits, Phasors & Three-Phase Systems (Doors 61–80)

## 1. Sinusoidal Quantities & Averages
- **Instantaneous Value:** $v(t) = V_m \sin(\omega t + \phi)$, with angular frequency $\omega = 2\pi f = \frac{2\pi}{T}$.
- **RMS (Effective) Value:** Equivalent DC value delivering the same heating power: $V_{\text{rms}} = \frac{V_m}{\sqrt{2}} \approx 0.707 V_m$.
- **Average Value (half-cycle):** $V_{\text{avg}} = \frac{2 V_m}{\pi} \approx 0.637 V_m$.
- **Form Factor & Crest Factor:** $K_f = \frac{V_{\text{rms}}}{V_{\text{avg}}} \approx 1.11$ (sine wave); $K_p = \frac{V_m}{V_{\text{rms}}} \approx 1.414$.

## 2. Phasors & Complex Impedance
- **Phasor Representation:** $\mathbf{V} = V_{\text{rms}} \angle \phi$ transforms sinusoidal differential equations into algebraic relations.
- **Element Impedances:**
  - Resistor: $Z_R = R$ (current in phase with voltage).
  - Inductor: $Z_L = j\omega L = j X_L$ (current lags voltage by $90^\circ$).
  - Capacitor: $Z_C = \frac{1}{j\omega C} = -j X_C$ (current leads voltage by $90^\circ$).

## 3. Series RLC Circuits & Resonance
- **Total Impedance:** $\mathbf{Z} = R + j(X_L - X_C)$, magnitude $|Z| = \sqrt{R^2 + (X_L - X_C)^2}$, phase $\theta = \arctan\!\left(\frac{X_L - X_C}{R}\right)$.
- **Phase Behavior:** $X_L > X_C$ is inductive (lagging); $X_L < X_C$ is capacitive (leading).
- **Series Resonance:** Occurs when $X_L = X_C \Rightarrow f_r = \frac{1}{2\pi\sqrt{LC}}$. Impedance is minimum ($Z = R$), current is maximum, and power factor is $1$.
- **Quality Factor ($Q$) & Bandwidth:** $Q = \frac{\omega_r L}{R} = \frac{1}{\omega_r R C} = \frac{f_r}{\text{BW}}$, where $\text{BW} = f_2 - f_1 = \frac{R}{2\pi L}$.

## 4. AC Power & Power Factor
- **Active (Real) Power:** $P = V_{\text{rms}} I_{\text{rms}} \cos\phi$ (watts, W).
- **Reactive Power:** $Q = V_{\text{rms}} I_{\text{rms}} \sin\phi$ (VAR).
- **Apparent Power:** $S = V_{\text{rms}} I_{\text{rms}} = \sqrt{P^2 + Q^2}$ (VA); complex power $\mathbf{S} = P + jQ = \mathbf{V}\mathbf{I}^*$.
- **Power Factor:** $\text{pf} = \cos\phi = \frac{P}{S}$. Purely resistive $\rightarrow 1$; purely inductive/capacitive $\rightarrow 0$.
- **Power Factor Correction:** Parallel capacitor bank supplies leading reactive power $Q_c = P(\tan\phi_1 - \tan\phi_2)$ to reduce line current and $I^2R$ losses.

## 5. Three-Phase Systems (Star & Delta)
- **Balanced Star (Y) Connection:** $I_L = I_{\text{ph}}$, $V_L = \sqrt{3}\,V_{\text{ph}}$ (line voltage leads phase voltage by $30^\circ$).
- **Balanced Delta ($\Delta$) Connection:** $V_L = V_{\text{ph}}$, $I_L = \sqrt{3}\,I_{\text{ph}}$ (line current lags phase current by $30^\circ$).
- **Three-Phase Power:** $P_{\text{total}} = \sqrt{3}\,V_L I_L \cos\phi = 3 V_{\text{ph}} I_{\text{ph}} \cos\phi$.

## 6. Power Measurement (Two-Wattmeter Method)
- **Readings:** $W_1 = V_L I_L \cos(30^\circ - \phi)$, $W_2 = V_L I_L \cos(30^\circ + \phi)$.
- **Totals:** $P = W_1 + W_2$, $Q = \sqrt{3}(W_1 - W_2)$, $\tan\phi = \sqrt{3}\,\frac{W_1 - W_2}{W_1 + W_2}$.