# ADAMU — Four Mathematical Instruments, One Research System

## From a spreadsheet, a proximity question and digit geometry to auditable mathematical inference

**Johannes Frederik Kruger**  
**ADAMU Research · Final publication edition · 2 December 2026**

How much can we learn about an unknown mathematical object from observations we are actually able to make? ADAMU is Johannes Frederik Kruger's research programme for answering that question with explicit assumptions, exact reconstruction and checkable evidence. Its four instruments grew from different lines of experimentation: God's Key / RXA, General Calculus, DOTS and APWR. Together they connect a legal discrete source, an algebraic trajectory, continuous uncertainty and a choice of the next observation.

The public demonstration below is intentionally small. It evaluates four historical APWR polynomials, retains a DOTS digit witness, proves a sharp General Calculus interval and selects threshold questions with RXA. All four polynomial values and the complete adaptive-versus-fixed comparison have been independently reproduced. In the declared example, adaptive acquisition uses 40% less query cost to reach the same target diameter and gives an 80% smaller worst-case diameter at budget 3. These percentages describe this example's specified sensors and costs.

## A personal path to the four instruments

Kruger has spent more than two decades supporting computer users in South Africa. His mathematics developed through making and testing working tools rather than beginning with a single finished theory. APWR started in a multi-sheet Excel workbook: dragging a generating formula down a sheet produced successive rows of integers to inspect. The spreadsheet constructions moved into Python, Android and then Rust, where the team could examine much larger candidates and retain the exact polynomial labels behind each result.

God's Key began with a different intuition: a system should respond to how close a generated result is to a known reference. In recovered early RXA work from 2024, the score was $J=|G-V|^P$, with historical exponents $P=15,9,1$ in different proximity bands. When a reference $V$ is genuinely supplied, this is a proximity score. Subsequent work turned that intuition into a more useful question: which *permitted measurement* should be requested next, and how much uncertainty can its answer remove?

General Calculus began as a descriptive engine for ordered observations, with tangent, boundary, motion, curvature, phase and projection outputs. The research later separated those descriptive outputs from certified bounds on whole families of compatible curves. DOTS began with a geometric representation of decimal digits; its development shifted toward retaining complete legal positional states and reconstructing them exactly. The four histories meet in ADAMU, but each instrument retains its own mathematical job.

| Instrument | Role in this article | Evidence type |
|---|---|---|
| God's Key / RXA | Choose a permitted query under a worst-case cost budget | Exact finite-action dynamic programming |
| General Calculus | Bound a residual trajectory without assuming a polynomial degree | Analytic bound with attainable endpoints |
| DOTS | Retain legal digit assignments, modular constraints and a reversible witness | Exact finite enumeration in the public example |
| APWR | Supply labelled quadratic integer trajectories | Exact polynomial evaluation and identity |

## The mathematical instruments

### 1. God's Key / RXA: observations with a price

Let $S$ be the set of currently feasible complete source states and $g(x)$ the target. Its remaining diameter is

$$
D(S)=\sup_{x,z\in S}|g(x)-g(z)|.
$$

Each single-use query $q$ has a positive integer cost $c_q$, a finite answer alphabet $Y_q$, and an observation relation $R_q(x,y)$. Its answer restricts the *same* source state: $S(q,y)=\{x\in S:R_q(x,y)\}$. For the remaining queries $Q$ and worst-path budget $b$,

$$
V(S,Q,b)=\min\left\{D(S),\quad
\min_{q\in Q,\,c_q\le b}\;
\max_{y:\,S(q,y)\ne\varnothing}
V\bigl(S(q,y),Q\setminus\{q\},b-c_q\bigr)\right\}.
$$

Stopping supplies the first term. A one-step choice followed by induction on the number of remaining queries supplies the second. This is ordinary minimax dynamic programming [1], applied here with a specified information contract and complete source states. It optimizes worst-case target diameter, with cost bounded along every branch; it does not optimize expected performance. Exhaustive policy search may grow exponentially.

### 2. General Calculus: keep every admissible curve

Let $h:[0,2]\to\mathbb R$ have a Lipschitz-continuous first derivative, with

$$
h(0)=h(2)=0,\qquad |h'(s)-h'(t)|\le\tfrac12|s-t|
\quad\text{for every }s,t\in[0,2].
$$

No polynomial degree is prescribed. The exact midpoint range is

$$
-\tfrac14\le h(1)\le\tfrac14.
$$

For completeness, write $h(1)=\int_0^1h'(t)\,dt=-\int_1^2h'(t)\,dt$. Therefore

$$
2h(1)=\int_0^1\bigl(h'(t)-h'(t+1)\bigr)\,dt,
$$

and the derivative bound gives $|2h(1)|\le 1/2$. Sharpness follows from the two admitted witnesses $h_\pm(t)=\pm t(2-t)/4$: each has endpoints zero, $\operatorname{Lip}(h_\pm')=1/2$, and midpoint $\pm1/4$. Any intermediate midpoint is attained by scaling these witnesses. The parabolas certify the extremes; the admissible family is much larger.

### 3. DOTS: legal digits remain attached to their number

An early DOTS codec represents a digit $d\in\{0,\ldots,9\}$ by

$$
A=\lfloor d/2\rfloor,\qquad
B=\lfloor\max(d-1,0)/2\rfloor,\qquad
M=\mathbf1_{d>0},\qquad d=A+B+M.
$$

This identity preserves a digit. The later instrument also retains legal digit sets, position locks, modular restrictions and a rank that reconstructs a complete number. Its applications include counting and ranking correlated assignments. In the public illustration, the leftmost digit is locked to 1; the hundreds, tens and units belong respectively to $\{0,1\}$, $\{5,7,8,9\}$ and $\{1,3,5,7\}$; and the integer's residue modulo 7 belongs to $\{1,2,4\}$. Sort all legal integers numerically and count ranks from zero. There are exactly 12:

$$
1051,1073,1075,1087,1093,1157,\underline{1171},1173,1177,1185,1187,1191.
$$

Thus rank 6 reconstructs $n=1171$ with digits $1|1|7|1$ and residue 2. This **fully specified public demonstration domain** reproduces the previously reported count, rank and selected parameter. It is a separately stated public instance; the retained historical DOTS index is not being represented as having these particular allowed-digit sets. The same selected parameter is carried unchanged into the next two instruments.

DOTS also studies directed binary corrections. For nonzero integer residual $R$, the 2-adic valuation $\nu_2(R)$ is the index of the lowest nonzero binary bit; under a one-dot-per-column correction rule it locates the first position that must be addressed. That scoped mechanism is outside the numerical example below.

### 4. APWR: exact trajectories with their labels

APWR's canonical trajectories have the form $P_{b,c}(m)=2m^2+bm+c$, and satisfy the identity

$$
8P_{b,c}(m)=(4m+b)^2-(b^2-8c).
$$

This is an algebraic identity, not a primality criterion. For APW07, $(b,c)=(-1,-13)$: at $n=1171$, $P(n)=2{,}741{,}298$ and both sides of the identity equal $21{,}930{,}384$. The historical catalogue retains 15 labels for 14 distinct quadratic trajectories, including one translated alias. The programme's larger prime-generation experiments and a restricted 3001-digit certified example are separate executable evidence, not consequences of the identity above.

## One integrated, reproducible example

We now **fix** the DOTS-selected parameter $n=1171$. The hidden label is exactly one of the four APWR trajectories in the table. Evaluate at $m=n+1=1172$; let $p_L=P_L(m)$.

| Label $L$ | $b$ | $c$ | $p_L$ |
|---|---:|---:|---:|
| APW07 | −1 | −13 | 2,745,983 |
| APW08 | −1 | −11 | 2,745,985 |
| APW04 | 1 | −35 | 2,748,305 |
| APW06 | 1 | 5 | 2,748,345 |

The target is the *unobserved* value $g(L,h)=p_L+h(1)$. The complete source is $(n,L,h)$, with the same $h$ throughout every query. The initial target interval for each label is $[p_L-1/4,p_L+1/4]$. A query reports only the sign of $p_L+h(1)+\eta_q-T_q$, where $\eta_q\in[-1/8,1/8]$ is fresh for that query. A reading on the threshold may return either sign. The sensor does not expose the raw value. All errors are bounded adversarially; there is no distribution or independence assumption. Costs below are declared abstract units.

| Single-use query | Threshold $T_q$ | Cost |
|---|---:|---:|
| `route` | 2,747,145 | 1 |
| `low_pair` | 2,745,984 | 2 |
| `high_pair` | 2,748,325 | 2 |

For every label/query pair, $|p_L-T_q|>1/4+1/8=3/8$. Hence the sign is fixed by the label, whatever admissible $h$ and fresh error are chosen. The sign of `route` separates the low and high pairs; `low_pair` separates APW07/APW08; `high_pair` separates APW04/APW06. Each accepted sign transcript restricts the same label and same $h$. A single-label leaf retains the sharp interval $[p_L-1/4,p_L+1/4]$ of diameter $1/2$.

The adaptive policy asks `route` and then asks only the discriminator for the returned pair. Its worst-path cost is $1+2=3$. The fixed comparator commits to a subset of the same three queries before seeing any answers, enumerates every affordable subset, and measures the maximum diameter of its feasible transcript classes. Queries can be asked in any order within a fixed subset because every answer here is forced by the label. A fixed batch of `low_pair` and `high_pair` costs 4 but leaves APW08 and APW04 with identical answers: both are above the low threshold and below the high threshold. Separating those labels also requires `route`, bringing the fixed cost to 5.

| Worst-path budget | Adaptive optimum diameter | Adaptive cost used | Fixed-batch optimum diameter | Fixed cost used; representative optimal subset |
|---:|---:|---:|---:|---|
| 0 | $4725/2$ | 0 | $4725/2$ | 0; none |
| 1 | $81/2$ | 1 | $81/2$ | 1; `route` |
| 2 | $81/2$ | 1 | $81/2$ | 1; `route` |
| 3 | $1/2$ | 3 | $5/2$ | 3; `route` + `high_pair` |
| 4 | $1/2$ | 3 | $5/2$ | 3; `route` + `high_pair` |
| 5 | $1/2$ | 3 | $1/2$ | 5; all three |

At budget 3, the diameter reduction relative to the optimal fixed batch is $(5/2-1/2)/(5/2)=4/5=80\%$. To attain diameter $1/2$, the best adaptive policy costs 3 and the best fixed batch costs 5, so the reduction is $(5-3)/5=40\%$. The lower bound of $1/2$ is unavoidable: even knowing the label leaves the complete admitted midpoint interval. A conventional decision tree supplied these same queries and costs attains the identical adaptive optimum.

## Reproduce the result

The accompanying [standalone Python script](adamu_public_demo.py) requires Python 3.9 or later and only the standard library. Run `python3 adamu_public_demo.py`. It explicitly enumerates the public DOTS domain and all fixed query subsets; it uses rational arithmetic for intervals and an exhaustive cached minimax recurrence for adaptive policies. It checks the four polynomial evaluations, the completed-square identity, the entire six-row table and both percentages. Its public digit domain is specified above so a reader can reproduce the result without any owner-held source archive. This small program is an independently inspectable presentation of the mathematics, not the full research engine.

## Lean proof source

The [public Lean proof source and verification notes](PROOFS.md) contain four scoped theorems from the independently checked corpus, together with a reproducible build. The repository's Actions page shows the public build status. These theorems support the exact statements listed there; the complete integrated application and Python controller are outside their formal scope.

## Evidence and scope

The example is analytic and synthetic: its sensor alphabet, thresholds, error bounds and costs are supplied premises. The algebra, interval proof and finite enumeration above allow readers to check its conclusions directly. An independent analytic replay of the original integrated fixture had already reproduced the four APWR values and full policy table before this publication edition was prepared.

Separately, an owner-held Lean 4.24.0 / Mathlib audit completed on 2 December 2026: run 26 compiled 79 statements at commit `7707f269992a353c2dc5c85105b21d82b664db17` with Mathlib baseline `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. Its Record 036 additions concern same-state posterior intersection, monotonicity of diameter bounds under restriction and a two-stage common-transcript equivalence. The audit does not formalize this full Python program, the Bellman recurrence or every continuous solver. Four scoped proof declarations are available now in the public repository; the rest of that audit remains owner-held.

There are open mathematical and practical questions. Can the finite-action search be pruned while preserving exact source witnesses? Can a real measurement workflow supply useful threshold queries and defensible costs? Can richer General Calculus observations be handled with comparably sharp certificates? These questions guide the next publications devoted to each instrument's history, achievements and limitations.

## References and provenance

1. Richard E. Bellman, *Dynamic Programming*, Princeton University Press, 1957; [publisher edition and description](https://press.princeton.edu/books/paperback/9780691146683/dynamic-programming). Background for the minimax dynamic-programming method; the recurrence and proof for this finite model are specified above.
2. [Lean 4](https://github.com/leanprover/lean4), official language and theorem-prover repository; [Mathlib](https://github.com/leanprover-community/mathlib4), official community library. These identify the proof tools, not an independent endorsement of all ADAMU results.
3. Python Software Foundation, [the `fractions` module](https://docs.python.org/3/library/fractions.html), used for exact rational arithmetic in the accompanying demonstration.
4. ADAMU Research, owner-held *Research Record 036*, Atlas revision 9, and independent verification run 26 (2 December 2026). These are provenance for the historical catalogue, the original integrated fixture and the precisely scoped audit; the public example above is self-contained.

**Disclosure.** Johannes Frederik Kruger directs ADAMU Research. ChatGPT and Codex assisted with source recovery, mathematical and executable checks, formal-proof preparation, coding and editorial work under his direction. The mathematical method and the publication claims are stated here at their evidenced scope.
