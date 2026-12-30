USE unitbreach;

-- 1. Handcrafted anchor doors (first door of each unit per subject)
INSERT IGNORE INTO doors
    (subject_code, door_number, unit_number, title, clue, question, reference_answer)
VALUES
    -- EEE (Electrical & Electronics Engineering)
    ('eee', 1,  1, 'The First Circuit',
     'Balance the node before current can chase voltage.',
     'State Kirchhoff''s Current Law (KCL) and explain why charge is conserved at a junction.',
     'The algebraic sum of currents entering a node equals zero (sum in = sum out), reflecting conservation of electric charge.'),
    ('eee', 21, 2, 'Core Flux Lock',
     'Magnetic pressure meets opposition in the iron core.',
     'Define magnetomotive force (MMF) and reluctance in a magnetic circuit.',
     'MMF is NI (ampere-turns) driving magnetic flux; reluctance is l / (mu * A), opposing flux establishment.'),
    ('eee', 41, 3, 'Rectifier Gate',
     'Fold the negative half before the load sees DC.',
     'Compare a half-wave and full-wave rectifier in terms of ripple and transformer utilization.',
     'Full-wave rectifiers have lower ripple frequency/factor, higher DC output, and better transformer utilization than half-wave.'),
    ('eee', 61, 4, 'Phasor Vault',
     'Lead and lag are separated by a quarter turn.',
     'Define power factor and state its value for a purely resistive and purely inductive load.',
     'Power factor is cos(phi) = P / S; it is 1 for purely resistive loads and 0 (lagging) for purely inductive loads.'),
    ('eee', 81, 5, 'Control Seal',
     'Feedback turns raw error into steady precision.',
     'Differentiate between open-loop and closed-loop control systems.',
     'Closed-loop systems use feedback to compare output with reference and reduce error; open-loop systems have no feedback path.'),

    -- EP (Engineering Physics)
    ('ep', 1,  1, 'Standing Echoes',
     'A hall''s memory lingers until absorption reclaims it.',
     'Define reverberation time and state Sabine''s formula parameters.',
     'Reverberation time is the time for sound energy density to drop by 60 dB; Sabine''s formula relates it to room volume and total absorption.'),
    ('ep', 21, 2, 'Matter Wave Breach',
     'Momentum hides a wavelength inside the vault.',
     'Write de Broglie''s wavelength relation and state its physical significance.',
     'lambda = h / p, showing moving particles exhibit wave-like behavior inversely proportional to momentum.'),
    ('ep', 41, 3, 'Fringe Cipher',
     'Path difference decides whether light builds or cancels.',
     'State the conditions for constructive and destructive interference in terms of path difference.',
     'Constructive: delta = n * lambda; destructive: delta = (2n + 1) * lambda / 2 for coherent sources.'),
    ('ep', 61, 4, 'Population Lock',
     'Amplification starts only when upper states outnumber lower ones.',
     'What is population inversion and why is it required for laser action?',
     'More atoms occupy an excited state than a lower state so stimulated emission dominates over absorption.'),
    ('ep', 81, 5, 'Thermal Grid',
     'Clean energy still obeys the laws of transfer.',
     'Briefly describe how a geothermal power plant generates electricity.',
     'Deep wells tap underground steam or hot water to drive a turbine-generator, then cool and reinject fluid underground.'),

    -- MFC (Mathematical Foundation for Computing)
    ('mfc', 1,  1, 'Logic Gate Zero',
     'Every statement has a shadow that flips its truth.',
     'State De Morgan''s laws for propositional logic or sets.',
     'Complement of a union equals intersection of complements; complement of an intersection equals union of complements.'),
    ('mfc', 21, 2, 'Relation Matrix',
     'Pairs tell you who reflexively points to themselves.',
     'Define reflexive, symmetric, and transitive relations.',
     'Reflexive: (a,a) in R; symmetric: (a,b) in R => (b,a) in R; transitive: (a,b),(b,c) in R => (a,c) in R.'),
    ('mfc', 41, 3, 'Spanning Lock',
     'Connect every vertex with zero cycles at minimum cost.',
     'Define a Minimum Spanning Tree (MST) and name two algorithms to find it.',
     'A spanning tree with minimum total edge weight; Kruskal''s and Prim''s algorithms find an MST.'),
    ('mfc', 61, 4, 'Counting Vault',
     'Order matters in arrangements; selection alone does not.',
     'Distinguish between permutations and combinations with their formulas.',
     'Permutations count ordered arrangements P(n,r) = n!/(n-r)!; combinations count subsets C(n,r) = n!/(r!(n-r)!).'),
    ('mfc', 81, 5, 'Probability Seal',
     'Update your belief the moment new evidence arrives.',
     'State Bayes'' theorem in words or notation.',
     'P(A|B) = [P(B|A) * P(A)] / P(B), updating posterior probability given observed evidence.');

-- 2. Procedural fill for remaining doors (1..100 per subject, 20 doors per unit)
INSERT IGNORE INTO doors
    (subject_code, door_number, unit_number, title, clue, question, reference_answer)
WITH RECURSIVE seq AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM seq WHERE n < 100
)
SELECT
    s_code.subject_code,
    seq.n AS door_number,
    CAST(((seq.n - 1) DIV 20) + 1 AS SIGNED) AS unit_number,
    CONCAT(
        UPPER(s_code.subject_code),
        ' Breach — Unit ',
        CAST(((seq.n - 1) DIV 20) + 1 AS CHAR),
        ' Lock #',
        CAST(((seq.n - 1) MOD 20) + 1 AS CHAR)
    ) AS title,
    CONCAT(
        'Cross-check your Unit ',
        CAST(((seq.n - 1) DIV 20) + 1 AS CHAR),
        ' notes and formulas to unlock Door ',
        CAST(seq.n AS CHAR),
        '.'
    ) AS clue,
    CONCAT(
        'Explain a core concept, theorem, or derivation from ',
        UPPER(s_code.subject_code),
        ' Unit ',
        CAST(((seq.n - 1) DIV 20) + 1 AS CHAR),
        ' for checkpoint ',
        CAST(((seq.n - 1) MOD 20) + 1 AS CHAR),
        '/20.'
    ) AS question,
    CONCAT(
        'Accurate syllabus-grounded explanation covering key definitions, assumptions, and formulas for ',
        UPPER(s_code.subject_code),
        ' Unit ',
        CAST(((seq.n - 1) DIV 20) + 1 AS CHAR),
        '.'
    ) AS reference_answer
FROM seq
CROSS JOIN (
    SELECT 'eee' AS subject_code
    UNION ALL SELECT 'ep'
    UNION ALL SELECT 'mfc'
) AS s_code;