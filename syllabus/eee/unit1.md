# EEE — Unit 1: DC Circuits & Network Fundamentals (Doors 1–20)

## 1. Charge, Current, Voltage & Power
- **Electric Current ($I$):** Rate of flow of charge, $I = \frac{dq}{dt}$ (amperes, A).
- **Voltage / Potential Difference ($V$):** Energy per unit charge, $V = \frac{dw}{dq}$ (volts, V).
- **Power ($P$):** Rate of energy transfer, $P = VI = I^2R = \frac{V^2}{R}$ (watts, W). Passive sign convention: $P > 0$ means absorbed; $P < 0$ means supplied.

## 2. Ohm's Law & Resistance
- **Ohm's Law:** $V = IR$ for linear, time-invariant ohmic elements.
- **Resistance & Resistivity:** $R = \rho \frac{l}{A}$, where $\rho$ is resistivity ($\Omega\cdot\text{m}$), $l$ is length, and $A$ is cross-sectional area.
- **Conductance ($G$):** $G = \frac{1}{R}$ (siemens, S).

## 3. Kirchhoff's Laws
- **Kirchhoff's Current Law (KCL):** Algebraic sum of currents entering a node is zero ($\sum I = 0$). Follows from conservation of electric charge.
- **Kirchhoff's Voltage Law (KVL):** Algebraic sum of voltages around any closed loop is zero ($\sum V = 0$). Follows from conservation of energy (conservative electrostatic field).

## 4. Series & Parallel Equivalents
- **Series Resistors:** $R_{\text{eq}} = R_1 + R_2 + \dots + R_n$.
- **Parallel Resistors:** $\frac{1}{R_{\text{eq}}} = \frac{1}{R_1} + \frac{1}{R_2} + \dots + \frac{1}{R_n}$. For two resistors: $R_{\text{eq}} = \frac{R_1 R_2}{R_1 + R_2}$.
- **Voltage Divider:** $V_k = V_{\text{total}} \frac{R_k}{R_1 + R_2 + \dots + R_n}$.
- **Current Divider:** $I_1 = I_{\text{total}} \frac{R_2}{R_1 + R_2}$ (for two parallel branches).

## 5. Source Transformations & Delta–Wye (Δ–Y) Conversion
- **Source Transformation:** Voltage source $V_s$ in series with $R_s$ $\leftrightarrow$ current source $I_s = V_s/R_s$ in parallel with $R_s$.
- **Delta to Wye:** $R_1 = \frac{R_{ab}R_{ca}}{R_{ab}+R_{bc}+R_{ca}}$, $R_2 = \frac{R_{bc}R_{ab}}{R_{ab}+R_{bc}+R_{ca}}$, $R_3 = \frac{R_{ca}R_{bc}}{R_{ab}+R_{bc}+R_{ca}}$.
- **Wye to Delta:** $R_{ab} = \frac{R_1R_2 + R_2R_3 + R_3R_1}{R_3}$ (cyclic permutations for $R_{bc}, R_{ca}$).

## 6. Nodal & Mesh Analysis
- **Nodal Analysis:** Apply KCL at non-reference nodes using node voltages; requires $N - 1$ equations for $N$ nodes. Supernodes handle voltage sources between non-reference nodes.
- **Mesh Analysis:** Apply KVL around independent planar meshes using mesh currents. Supermeshes handle current sources shared by two meshes.

## 7. Network Theorems (DC)
- **Superposition Theorem:** In a linear bilateral network with multiple sources, the response is the sum of responses from each independent source acting alone (turn off others: voltage source $\rightarrow$ short circuit, current source $\rightarrow$ open circuit). Not valid directly for nonlinear power ($P \propto V^2$).
- **Thévenin's Theorem:** Any linear two-terminal network reduces to $V_{\text{th}}$ (open-circuit voltage) in series with $R_{\text{th}}$ (equivalent resistance with independent sources turned off).
- **Norton's Theorem:** Dual equivalent with $I_{\text{sc}}$ in parallel with $R_N = R_{\text{th}}$.
- **Maximum Power Transfer Theorem:** Load receives maximum power when $R_L = R_{\text{th}}$; $P_{\max} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}}$ (50% efficiency at maximum power).