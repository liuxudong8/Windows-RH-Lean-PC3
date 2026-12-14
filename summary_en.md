# RH / QRH / BSD Project Stage Summary (2026-12-14)

**Nature of this round**: external-progress audit and self-repositioning. **No new proofs are produced here.** Three things are done: the exact scope of three external claims is delimited, each of our own lines is re-aimed, and every stale statement of scope is listed for correction.

**Scope disclaimer**: for the OpenAI manuscripts we read only public abstracts, repository notes and third-party checking records — **no paper-by-paper verification**. For the Alpöge / Sernau Lean archives we performed only static scanning (`_rh14_zeroside/09`) — **no full read**. Every "scope" judgement below rests on public text and is not an adjudication of correctness.

---

## 0. One-sentence verdict

**Thin on mathematics, thick on method. Mathematical content can be overtaken (it was, twice, this round); checking capacity cannot.**

---

## 1. The three external developments, and their exact scope

### 1.1 BSD (OpenAI, 2026-10-06)

- **Scale**: 722 manuscripts / 372 families. Two are BSD: `Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank` and `The Selmer converse for elliptic curves at every prime`.
- **Statement** (OA1 Thm 1.1): for $E/\mathbb{Q}$ and any prime $q$, if $s_q(E)\in\{0,1\}$ then
  $$r(E)=a(E)=s_q(E),\qquad \#\mathrm{Sha}(E/\mathbb{Q})<\infty,$$
  and the leading-term formula holds. Here $s_q$ is the $\mathbb{Z}_q$-corank of the full $q$-power Selmer group $\mathrm{Sel}_{q^\infty}$.
- **Wall one (rank)**: $r\le\mathrm{corank}$ holds always, so the hypothesis already forces $r\le1$. **Rank ≥ 2 can never satisfy the antecedent** — not a technical omission, the hypothesis has no room for them.
- **Wall two (curve-level)**: one still needs some prime $q$ with $s_q\le1$. If $\mathrm{Sha}[p^\infty]$ has positive corank at some $p$, then $s_p\ge2$ and the curve falls outside.
- **Where global finiteness is anchored**: OA1 claims finiteness of the *entire* Sha from a single $q$, citing the companion paper (every prime) for the rank and finiteness statements. Accurate reading: **for curves covered by the corank hypothesis, the whole Sha (all prime components) is finite** — not "Sha is finite for all curves".
- **What is genuinely new**: not "Sha finite" (for rank ≤ 1 this dates to Kolyvagin 1989, with modularity now a theorem), but (i) **direction** — Selmer corank implies analytic rank, with no analytic input assumed; (ii) **constants** — the exact valuation of the leading term at every odd prime (2-primary supplied by a third paper).
- **Verification status**: no independent human review; 235 of 372 families carry Lean links, the BSD / Hodge / Kakeya groups carry none; audit column reads `unchecked`; three papers were withdrawn on 10-07 for a sign error (not the BSD ones). Sarnak: "I will not call it a theorem until humans have reviewed it."
- **Already being consumed**: arXiv:2612.02859 (Colliot-Thélène–Skorobogatov, 12-01) uses it as a black box to obtain the first unconditional cases of the Hasse principle for K3 surfaces; arXiv:2610.09370 uses it for a family of twin-prime curves. This is the signal worth noting — it is being used by the field although nobody has checked it.
- **Companion**: a Goldfeld-type density result (density-one set of quadratic twists). A **density statement**, not a curve-by-curve one.

### 1.2 RH / GRH for Dirichlet L (Alpöge–Claude 2026-11-20; Sernau rewrite 11-25)

- **Original**: 175,187 Lean files, ~17.4 million lines.
- **11-21**: Lean FRO + Mathlib Initiative certified statement and proof; Sutherland compiled every module and replayed with several independent kernels (nanoda, con-leche, lean4lean); the five main theorems depend only on `propext`, `Classical.choice`, `Quot.sound`.
- **11-25**: Sernau and colleagues released a rewrite, ~300k lines (477k with comments), 803 files, which became the community mainline.
- **Status**: **nobody has read it through.** That is the only layer not yet removed.
- **Key correction**: **(M) has been closed by the rewrite.** Alpöge's 164-page manuscript says (M) `is not proved here`; in the Sernau version, comparison with Theorem C makes the main term $h\ge0$ drop out, leaving the bound on $m\cdot rem$, which is exactly (M) — now a corollary. The exponent $x^{-1/2}$ comes from $m\asymp\sqrt{x}$, the number of theta lifts in a chain ("Since $m\ge\sqrt{x}$, this gives $R(x)\le x^{-1/2+\varepsilon}$"); **$m$ is a count, not a squeezed free parameter.**

### 1.3 ERH (OpenAI, 2026-12-12)

- Twelve new manuscripts, including the extended RH for Dedekind $\zeta$ of all number fields ($\Re s>7/8$ zero-free); the formal statements passed machine checks (Sutherland). The authors themselves caution: the machine confirms the written proposition, not that the proposition equals the paper's claim.

---

## 2. BSD side: re-audit

### 2.1 Forward / reverse

| Direction | Content | Our status |
|---|---|---|
| **Forward** (analytic → algebraic) | $2^{r}\le\#Sel_2$; Kolyvagin ($L\ne0\Rightarrow r=0$); descent exact sequence; Sha finite | **all axioms** (`sel2_rank_bound`, `kolyvagin_descent_bound`, A7) |
| **Reverse** (algebraic → analytic) | $r\Rightarrow L^{(r)}(1)\ne0$ and $>0$, i.e. **excluding higher-order vanishing** | **theorems + per-curve machine closure**: 37a1 via $L'(E/K,1)=L'(E,1)L(E^5,1)$ with interval arithmetic on both factors; 389a1 via $L''/2\in[0.75837,0.76026]$ |

Neither direction passes through Gross–Zagier's Heegner-point mechanism (`BSD/Main.lean:307`). **Exceptions must be labelled**: in the generic symmetry framework the rank-1 component still consumes K–GZ (`BSD/Positivity/Positivity.lean:69`); the rank-2 $L''\ne0$ does not (same file, :216). **The per-curve branch and the generic branch must never be conflated.**

### 2.2 Coverage determination

- **37a1 / $K=\mathbb{Q}(\sqrt5)$**: $\#Sel_2=2$ ⟹ corank 1 ⟹ **inside**. Transferable via Artin decomposition $E(K)=E(\mathbb{Q})\oplus E^5(\mathbb{Q})$, so this line's axiom debt can be compressed into a single named gate.
- **389a1**: $\#Sel_2=4$, $SelDim=2$ ⟹ corank 2 ⟹ **outside**; and it cannot be twisted into a low-corank case (finiteness of Sha does not transfer under quadratic twists).

### 2.3 Three strengths of "Sha finite"

| Strength | Content | What we have | Covered? |
|---|---|---|---|
| (a) $\mathrm{Sha}[p^\infty]$ finite | $p$-component finite | `sha11_finite_389` ($p=11$; literature theorem as axiom + real assembly) | No (corank 2) |
| (b) order of $\#\mathrm{Sha}[p]$ | a definite number | `sha11_order_one_389`, `sha2_order_one_389` (each $=1$) | No ($\#\mathrm{Sha}$ is an unknown in their formula) |
| (c) whole Sha finite | all $p$ at once | only `ShaFiniteEK` for 37a1/K, entirely rented | Yes (within rank ≤ 1) |

**Finiteness is a second-order conclusion; the order is first-order.** Our strongest asset is the order; the claim supplies finiteness. So "Sha finiteness is useless" fails: (b) has no substitute, (a) has none at corank 2, and (c) was always rented.

### 2.4 Conclusion

**We are not behind.** Forward was always the rented half; reverse is the half we proved ourselves. If the claim holds, the rent gets cheaper (13 axioms → 1 gate); it does not void an asset. State the cost plainly: the mathematical significance of the 37a1/K line compresses further to "formalisation + per-curve assumption-free closure" — not a new loss, but its original positioning.

### 2.5 Actions

1. Add `BSD/LowCorankGate.lean`: one `axiom bsd_low_selmer_corank` with full provenance (repository / date / family index / `unchecked` / Sarnak's position), plus `weak_BSD_37a1_of_low_corank`. **Do not retire the original axioms**; keep the descent exact sequence as a second, independent path.
2. Move 389a1 to the front: external phrasing changes from "we did weak BSD" to "machine verification at rank ≤ 1 plus a computable layer at rank 2".
3. G1 (integral Sha finiteness for 389a1 at rank 2) stays open, and is structurally unreachable from that claim.
4. Next target with discriminating power: curves with non-trivial $\#\mathrm{Sha}$ (`rank2_status.md` G9), not more "proving Sha finite".

---

## 3. QRH side: repositioning

### 3.1 The target died twice

K-GRH is a common special case of the GRH in §1.2 and the ERH in §1.3 — **weaker than both**. As "prove K-GRH" its value is zero. On the Lean side we hold a skeleton (`bgs3_pair_expansion`, `bgs5_khat_fourier_supp` still owed); the other side has a kernel-checked library. Continuing on this target means reproducing a delivered product at 0.1% progress.

### 3.2 Three assets untouched (independent of RH's truth and of (M))

1. **The 7/8 verdict (theorem-level exclusion)**: within the certified class $2\lambda\le1$, $C_\eta\ge C_{MT}=1.3274993$, while 7/8 needs $C\le1.125$ — a 15% gap (CCLM Cor.14). This records "this road is closed"; **proving 7/8 by another route confirms it rather than refutes it**.
2. **The $Q(0)\ge1$ negative result**: $Q(0)=\int\eta^4=\int f^2\ge1$ (equality only for the uniform weight), hence for the union $\zeta_K=\zeta\cdot L(\chi_5)$ the Hilbert-space inequality $2-C_{MT}(f)-Q(0)(f)\le0$ holds identically — the second-moment method fails outright for products of $L$-functions.
3. **The cross-family pairing explicit formula (Theorem 3.1′)**: zeros of $\zeta$ and of $L(\chi_5)$ paired across families, main term $f(0)$, prime terms killed at $O(x^{-1/2})$ ($\sup\left|\sum_p\chi_5(p)/\sqrt p\right|\le2.457$, $X\le5\times10^6$). **Evidence strength: self-proof plus numerics, no external verification.**

### 3.3 Load-bearing-point audit: locally true, globally overreached

The global conclusion of `_rh14_zeroside/09` ("nowhere in 175,190 files does the arithmetic of $\zeta$ produce $1/2$") **does not hold**, and the failure mode is exactly the one recorded in `stage_4_summary` P.5: the `**` wildcard matched a single level, and zero hits were read as non-existence.

- **What survives locally**: the content of `proposition_size_bound` (`LipschitzWeightAndMinimum.lean:522-526`) really is just $(\tfrac12+\varepsilon)+(\tfrac12-\varepsilon)=1$; that step is empty.
- **What survives as a criterion**: **a parameter that can be realised as (i.e. $\simeq$) a `Finset` is structural; one that is only sandwiched is free.** By this criterion, $m$ in the Sernau version is a theta-lift count, hence structural ⟹ **M0 was completed by them, not by us**.
- **Asset revaluation**: the load-bearing-point audit drops from 1 to 0.5. Not "they took our work", but "they used our criterion — and used it correctly".

### 3.4 Actions

**Port, don't rebuild**: Landau-type one-sided lemma (interval version), the two-scale identity with $rem$ normalisation, the Stepanov-type auxiliary function and the theta-lift count ($m\ge\sqrt{x}$). Justification: porting has already worked twice — `SylvesterInertia` moved in verbatim (356 lines, 30 declarations, 1.06 MB olean); `DirichletLZeroWindow` was abstracted into a zero-dependency module and turned `zerosLChi5_bounded_finite` from an axiom into an axiom-free theorem.

---

## 4. List of stale statements to fix (document-level defects)

1. **`stage_4_summary.md` S.2**: "the paper concedes (M) `is not proved here`" — **stale**; (M) is closed. Three credibility layers collapse to two: kernel-checked / not read through.
2. **`stage_4_summary.md:32` and the `QRH.lean` docstring**: "current formalisation target: K-GRH", "main theorem S7.1 skeleton" — **stale**; should read "K-GRH as testbed, producing method boundaries and load-bearing-point audits".
3. **`QRH_summary.md` lines 31–32** ("$A\to1$ is far stronger than $A\le1.125$, so reaching 1 settles 7/8 in one stroke") **contradicts** line 49 of the same file ("$A\to1$ is the trivial limit; $\Sigma/N\to0$ only means the bound degenerates, giving no information") and line 27 ("1 is below 1.3275 too, it is not a limit inside the certified class"). Lines 31–32 are the wrong side. Delete them or mark them as a refuted pseudo-target.
4. **`BSD/ExclusionReduction.lean:18`**: "after the vanishing layer (ord ≥ 1, component Kolyvagin contrapositive, theorem-level), the exclusion layer ⟺ $L'(E/K,1)\ne0$" — a forward-direction tool written into a reverse-direction module. Rewrite in two parts: **the vanishing layer is supplied by the forward direction; the exclusion layer is supplied by interval arithmetic.**
5. **`_rh14_zeroside/09`**: demote the global conclusion to the local one, and record the scanner's capability boundary alongside it.

---

## 5. Meaning: in mathematics, and in method

### 5.1 Mathematics

**About 1.5 positive results:**

- **The $n\le m$ complete-closure criterion**: for $[K:\mathbb{Q}]=m$ and rank $n$, complete closure (both rank equalities plus both Sha finiteness statements) holds iff there is an all-ones allocation iff $n\le m$; when $n>m$ some component must have rank ≥ 2. This is a **conservation law of difficulty**, turning "which cases are genuinely new" into a decidable combinatorial condition.
- **The cross-family pairing explicit formula** (Theorem 3.1′) — pending external verification, not counted as established.

**Two negative results:**

- 7/8 is excluded inside the certified class at theorem level (quantitative; the boundary is tight: the numerical $A$ saturates at 1.3078, within 1.5% of $C_{MT}$).
- $Q(0)\ge1$ makes the Hilbert-space inequality fail identically for products of $L$-functions.

**Everything else is instantiation of known results**: weak BSD for 37a1/K is a GZ–Kolyvagin special case (and we bypass GZ via interval arithmetic); rank 2 for 389a1 is an LMFDB fact; $\#\mathrm{Sha}[11]=1$ agrees with LMFDB's $\#\mathrm{Sha}=1$ and only the route is ours.

**Reservation**: no literature search was done for the $n\le m$ criterion; it may be folklore. At best it is a precise citable formulation, not necessarily a first discovery.

### 5.2 Method (six items, all evidenced)

1. **Auditable residual-debt bookkeeping**: unproved items split into A (scope placeholder) / B (numeric pin) / C (mathematical pin) / D (removable), each axiom given an upgrade path, `#print axioms` run end-to-end — producing a finite list of "how many remain, of what nature".
2. **False-premise capture**: `OmegaReg389 := 0` conjoined with $0.759291598\le\Omega\cdot Reg$ unfolds to `False`, so the whole chain is derived from a falsehood with a clean receipt and zero information (**lesson: axioms are not checked for satisfiability; a clean receipt ≠ information**; remedy: `anchor_consistent_389`); `lfun_dirichlet_series` is false for $0<\Re s\le1$ (the series converges only for $\Re s>1$); `khat_lipschitz` is false under the original closed form (division by zero at $u=\pm\sqrt2/(2\pi)$).
3. **Cycle-debt detection**: Lean's one-way imports force already-proved theorems down to axioms; diagnosed and broken (SelmerLayer pushed down, rank proved on the $\mathbb{Q}$ side).
4. **Separate accounting for computational trust vs mathematical assumption**: 161 `native_decide` items listed separately, each with an independently checkable form ($1017^{801}\cdot10^{60}<1250^{801}$).
5. **Scope before proof**: $\delta=\log(T/2\pi)/(2\pi)$ rather than $\log T/2\pi$ (15.6% difference, systematically removing 27% of the excess); the $\log q$ linear term in $N_L$ (the $\zeta$-scope misuse generated a spurious main term of order $10^5$); support truncation for $f_0$ (otherwise $\int|f_0|=\infty$, Bochner returns 0, and a real proof becomes vacuous). **The first killer in formalisation is a wrong statement, not a hard proof.**
6. **Auditing someone else's proof**: locating the load-bearing point of 17.4 million lines at a single identity, and extracting the structural-vs-free criterion — while recording the boundary at which the audit itself fails.

### 5.3 Meta-conclusion

The real product is not a theorem but a repeatable move: **given an enormous formal artifact (ours or another's), locate the load-bearing point, decide which step is empty, which parameter is free, which hypothesis is unsatisfiable, and compress the answer into a finite list.** Proof production is now in surplus; verification capacity is scarce. This move appreciates as artifacts multiply.

### 5.4 Keep three / drop three

**Keep** (none depends on any unverified claim being true):

1. the $n\le m$ complete-closure criterion;
2. the bookkeeping method of `BSD_axiom_audit.md` plus false-premise detection;
3. the load-bearing-point method of `_rh14_zeroside`, **together with the mistake it made**.

**Drop**:

1. S7.1 as a machine for proving 7/8 (excluded inside the class by CCLM, absorbed outside by ERH);
2. reproducing the 13-axiom route for 37a1/K (one gate suffices);
3. "prove Sha finite" as a goal in itself (settled for rank ≤ 1, unattainable for rank ≥ 2).

---

## 6. Sources

- OpenAI manuscripts and audit status: the `openai/math` repository; the `Exact Birch–Swinnerton-Dyer Formula from Low Selmer Corank` PDF; third-party checking records (felloai).
- Use and consumption: arXiv:2612.02859; arXiv:2610.09370; The Paper (澎湃新闻) reports, October 2026.
- Alpöge / Sernau: alpo.ge/remark.pdf; github.com/lsernau/grh-lean; Sutherland's verification pages (math.mit.edu/~drew/shortgrh/); M. Rubinstein, *An Outline of the Shortened Proof of the Riemann Hypothesis*; arXiv:2612.09198; arXiv:2612.08225 (Riemann Proof Atlas).
- ERH: the twelve manuscripts released 2026-12-12; The Paper report, December 2026.
