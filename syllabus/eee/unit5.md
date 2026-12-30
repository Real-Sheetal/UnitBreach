# EEE — Unit 5: Transformers, Rotating Machines & Control Basics (Doors 81–100)

## 1. Ideal & Practical Transformers
- **Turns & Voltage Ratio:** $\frac{V_1}{V_2} = \frac{N_1}{N_2} = \frac{I_2}{I_1} = a$ (for an ideal transformer).
- **EMF Equation:** $E_1 = 4.44 f \Phi_m N_1$, $E_2 = 4.44 f \Phi_m N_2$.
- **Reflected Impedance:** $Z_1' = a^2 Z_2$ when transferring a secondary impedance to the primary side.
- **Losses & Efficiency:** Core (iron) losses are nearly constant (hysteresis + eddy currents); copper losses vary with load ($I^2R$). Efficiency $\eta = \frac{P_{\text{out}}}{P_{\text{out}} + P_{\text{core}} + P_{\text{cu}}}$, peaking when $P_{\text{core}} = P_{\text{cu}}$.

## 2. Transformer Testing & Regulation
- **Open-Circuit (No-Load) Test:** Performed on LV side at rated voltage; yields core loss and magnetizing branch parameters.
- **Short-Circuit Test:** Performed on HV side at reduced voltage for rated current; yields full-load copper loss and equivalent leakage impedance.
- **Voltage Regulation:** $\text{VR} = \frac{E_2 - V_2}{E_2}$ (no-load reference) or $\frac{V_{2,\text{nl}} - V_{2,\text{fl}}}{V_{2,\text{fl}}}$.

## 3. DC Machines (Generators & Motors)
- **Generated EMF:** $E_g = \frac{P \Phi N Z}{60 A}$.
- **Torque Equation:** $T \propto \Phi I_a$.
- **Back EMF (Motor):** $E_b = V - I_a R_a$; regulates armature current ($I_a = \frac{V - E_b}{R_a}$).
- **Speed Relation:** $N \propto \frac{E_b}{\Phi}$; flux weakening raises speed above rated values.

## 4. Three-Phase Induction Motors
- **Synchronous Speed:** $N_s = \frac{120 f}{P}$ (RPM).
- **Slip ($s$):** $s = \frac{N_s - N_r}{N_s}$; rotor frequency is $f_r = s f$.
- **Operating Regimes:** $s = 0$ at synchronous speed (no torque); $0 < s < 1$ in motoring mode; $s > 1$ in braking; $s < 0$ in generating mode.

## 5. Control Systems Fundamentals
- **Open-Loop vs. Closed-Loop:** Open-loop has no output measurement/feedback; closed-loop compares feedback with reference to reject disturbances and reduce steady-state error.
- **Transfer Function:** Ratio of Laplace transform of output to input under zero initial conditions, $G(s) = \frac{Y(s)}{R(s)}$.
- **Block Diagram & Stability:** Feedback loop gain is $\frac{G(s)}{1 + G(s)H(s)}$ (negative feedback); characteristic equation $1 + G(s)H(s) = 0$ governs pole locations and stability.