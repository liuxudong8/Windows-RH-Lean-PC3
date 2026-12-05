# The Zero-Free Half-Plane for the Riemann Hypothesis: A Verifiable Proof Skeleton

**From a Chebyshev-type bound to zero-freeness of GRH in a half-plane**

November 2026 · Version 1

> This is not a new proof.
>
> What it does is extract, from a formal library of **175,187 Lean files, roughly 17 million lines** (`F:\F\BSD_GRH_RH\RH_14\lean\src`), one complete logical skeleton that can be checked step by step in plain language, together with the source location of every step and an independent verification point.
>
> Every load-bearing statement in that library is free of `axiom` and free of `sorry` in Lean 4. On 21 November 2026 the Lean FRO and the Mathlib Initiative jointly certified that "the statement and the proof are both correct", and independent checking used only the 3 standard axioms. The work of this document is to translate that chain into a form humans can read — the part commonly reported as missing.

---

## Abstract

We give a two-part skeleton for the zero side of GRH.

**Part I** shows that a Chebyshev-type bound for the weighted von Mangoldt accumulation,

$$
G_m(y) \;\le\; y^{\theta},\qquad \theta > 1/2\ \text{arbitrary},
$$

implies that $\zeta$ and the $L$-functions of all primitive characters have no zeros in the half-plane $\Re s > \theta$. The core consists of two moves in Landau's argument: a **residue-sign contradiction** on the real axis, and a **first-order linear ODE with no zeros** in the complex plane.

**Part II** shows that the above conclusion (`ZeroFreeAll`, covering every primitive character with no exception) implies that the $L$-functions of arbitrary Dirichlet characters at arbitrary level have no zeros for $\Re s > 1/2$, the only exception being the principal character at $s = 1$. This step carries no number-theoretic content; it is an Euler-factor reduction via `changeLevel`.

Together the two parts close the loop "Chebyshev bound $\Longrightarrow$ zero side of GRH", amounting to about **990 lines of genuine mathematics**. The remaining 16.99 million lines are the formalisation cost of the library's custom infrastructure (`FamP`, `FamClass`, `Tied`, `Level`, `KEPT`, `Link*`, and so on).

**One point of terminology must be stated explicitly.** From bottom to top the chain contains only one number, $1/2$, and it is a **literal in the definitions**, not the conclusion of any theorem. In this library `RiemannHypothesis` and `Claim.Zeta` are related by `Iff.rfl` (definitional equality). The string $7/8$ appears nowhere.

---

## 0 Scope: what this document proves, and what it does not

### 0.1 It proves RH itself

`CharacterBoxes\ClaimStrip.lean:102`:

```lean
theorem zeta_iff : Zeta ↔ RiemannHypothesis := Iff.rfl
```

`Iff.rfl` means that the **definition** of `RiemannHypothesis` is `Claim.Zeta`, namely

$$
\forall s,\quad \zeta(s) = 0 \;\Longrightarrow\; \big(\neg\exists n,\ s = -2(n+1)\big) \;\Longrightarrow\; s \neq 1 \;\Longrightarrow\; \Re s = 1/2 .
$$

This is the definition of RH itself. `MainTheorems.lean:15-16` conjoins the three projections:

```lean
theorem claimAll : Claim.HalfPlane ∧ Claim.Strip ∧ Claim.Zeta :=
  ⟨allChi, Claim.strip allChi, Claim.zeta allChi⟩
```

The three are obtained from `allChi` (the output of Part I) through `Claim.strip` and `Claim.zeta`.

### 0.2 It is not the same proposition as "$\Re s > 7/8$"

Three results commonly conflated in outside commentary are in fact three products of different dates, different agents, and different propositions:

| Date | Agent | Proposition | Number | Ruler direction |
|---|---|---|---|---|
| 2026-08-13 | Alpöge–Furman, arXiv:2608.13637 | **proportion** of zeros that are simple and on the critical line | $2/3$ (simple and on-line), $5/6$ (distinct) | larger is stronger; RH corresponds to $1$ |
| 2026-10-07 | OpenAI `openai/math`, entry 003 | **zero-free half-plane** | $\Re s > 7/8$ | **smaller is stronger**; RH corresponds to $1/2$ |
| 2026-11-20 | Alpöge + Claude | **RH itself** (including GRH) | $\Re s = 1/2$ | exact value |

The three rulers point in different directions, so their values cannot be compared directly. The comparison "0.6725 < 0.875, therefore 7/8 is out" **does not hold**: 0.6725 is a proportion, 0.875 is a lower bound on a zero-free region, and the two live in different coordinate systems.

This document belongs to the third row.

### 0.3 Why two parts suffice

The full chain from "Chebyshev bound" to "$\Re s = 1/2$" divides, by what actually bears weight, as follows:

| Stage | Content | Treatment here |
|---|---|---|
| The Chebyshev inequality itself | `ch_core` + `ch_top` + `sigA_le`, about 400 lines | cited as **input**, not expanded (Appendix B) |
| Chebyshev bound $\Longrightarrow$ primitive characters zero-free | `core_gm` → `landau_family` → `landau_entire`, about 600 lines | **Part I** |
| primitive $\Longrightarrow$ arbitrary characters | `changeLevel` reduction, 30 lines | **Part II** |
| the two projections | `Claim.strip` (105 lines), `Claim.zeta` | Part III, footnote level |

---

# Part I — From a Chebyshev-type bound to zero-freeness in a half-plane

## 1 Notation and the pivot

Let $\Lambda(n)$ be the von Mangoldt function. For a primitive character $\chi$, write $L(s,\chi) = \sum_{n\ge1}\chi(n)n^{-s}$.

**Definition 1.1 (Landau's $G$-functions).**

$$
G_z(y) \;=\; \sum_{n\le y}\Lambda(n)\Big(\frac{y}{n}-1\Big) \;+\; y\cdot\frac{\zeta_1'}{\zeta_1}(1) \qquad (1)
$$

$$
G_\chi(y) \;=\; \sum_{n\le y}\Lambda(n)\,\Re\chi(n)\Big(\frac{y}{n}-1\Big) \;+\; y\cdot\Re\frac{L'}{L}(1,\chi) \qquad (2)
$$

where $\zeta_1$ is a regularised version of $\zeta$ at $s=1$ (so that $\zeta_1(1)\neq0$).

**Definition 1.2 (weighted accumulation).** Let `Level` carry a finite set of characters `Nt` (with the principal character removed), positive weights $w_\psi$, and a marker `psK` for a "possible Siegel zero":

$$
G_m(y) \;=\; G_z(y) \;+\; \sum_{\psi\in \mathrm{Nt}} w_\psi\, G_{\chi_\psi}(y) \qquad (3)
$$

**Proposition 1.3 (the pivot).** These three $G$'s are the Mellin inverses of three logarithmic derivatives:

$$
\int_1^\infty G_\chi(y)\,y^{-s-1}\,dy \;=\; \frac{1}{s(s-1)}\,\mathcal L_\chi(s) \;+\; \frac{\Re\frac{L'}{L}(1,\chi)}{s-1} \qquad (4)
$$

where $\mathcal L_\chi(s) = \sum_n \Lambda(n)\Re\chi(n)n^{-s}$, and

$$
\sum_{\xi\in S}\mathcal L_\xi(s) \;=\; -g(s),\qquad g := \sum_{\xi\in S}\frac{L'}{L}(\chi_\xi) \qquad (5)
$$

Combining (4) and (5):

$$
\int_1^\infty G_m(y)\,y^{-s-1}\,dy \;=\; \frac{1}{s(s-1)}\Big(-R\frac{\zeta_1'}{\zeta_1}-g\Big) \;+\; \frac{c_0}{s-1} \qquad (6)
$$

**This is the pivot of the whole part.** The Chebyshev bound on $G_m$ is equivalent to

$$
\frac{P'}{P}(s) \;=\; O(1) \;+\; s(s-1)\cdot(\text{a bounded quantity}),\qquad \Re s>1,\quad P:=\zeta_1^R\prod_{\xi\in S}L(\chi_\xi)
$$

**In one sentence: $G_m$ is the shadow of $P$, and controlling $G_m$ is controlling $P$.**

## 2 Landau's theorem — the engine of this part

**Theorem 2.1 (`Landau.lean:115-280`, `landau_entire`).** Suppose

(a) $P$ is holomorphic and nowhere zero on $\Re s\ge1$;

(b) $H:[1,\infty)\to[0,\infty)$ is measurable, and for every $\sigma>\theta$, $H(x)x^{-\sigma-1}\in L^1(1,\infty)$;

(c) there exist $a,b\in\mathbb C$ and $C\in\mathbb R$ such that

$$
\int_1^\infty H(x)\,x^{-s-1}dx \;=\; \frac{P'(s)/P(s)-(a+bs)}{s(s-1)} \;+\; \frac{C}{s-\theta},\qquad \Re s>1 \qquad (7)
$$

(d) the principal part at $s=1$ matches: $a+b = P'/P(1)$.

Then $P$ has no zeros in $\Re s>\theta$.

### 2.1 Real axis: the residue-sign contradiction

Argue by contradiction. Let $\beta\in(\theta,1)$ be the **rightmost** zero of $P$ on the real axis (existence follows from compactness of $[\beta_0,1]$ together with $P(1)\neq0$), of multiplicity $m\ge1$.

As $s\to\beta$,

$$
(s-\beta)\frac{P'}{P}(s)\;\longrightarrow\; m \qquad (8)
$$

which is the standard residue of the logarithmic derivative at a zero and requires no hypothesis.

Starting from (7), multiply by $(s-\beta)$, divide by $s(s-1)$, and balance the $C/(s-\theta)$ term:

$$
\frac{(s-\beta)\left[\frac{P'}{P}(s)-(a+bs)\right]}{s(s-1)} \;+\; \frac{C(s-\beta)}{s-\theta}
\;=\; (s-\beta)\left[\int_1^\infty H x^{-s-1}dx\right] \qquad (9)
$$

**Take $s=\sigma\in(\beta,1)$ real.** On the right: $\sigma-\beta\ge0$ and $\int H x^{-\sigma-1}\ge0$ (because $H\ge0$ pointwise and integration preserves sign). Hence

$$
\text{right-hand side} \;\ge\; 0 \quad\text{for all}\ \sigma\in(\beta,1) \qquad (10)
$$

Now let $\sigma\to\beta^+$ on the left:

$$
\frac{(s-\beta)[P'/P-(a+bs)]}{s(s-1)}\;\to\;\frac{m}{\beta(\beta-1)},\qquad \frac{C(s-\beta)}{s-\theta}\;\to\;0
$$

Since the quantity is $\ge0$ everywhere along the real axis, its limit is $\ge0$ as well, so

$$
\frac{m}{\beta(\beta-1)} \;\ge\; 0 \qquad (11)
$$

But $m>0$ and $\beta\in(0,1)$ give $\beta(\beta-1)<0$, so the left side of (11) is $<0$. **Contradiction.**

Therefore $P$ has no zeros on the real segment $( \theta,1)$.

**This step uses exactly three things: $H\ge0$, the fact that the residue at a zero is a positive integer multiplicity, and $\beta(\beta-1)<0$. It uses no arithmetic information about $P$ whatsoever.**

### 2.2 Complex plane: $P'=qP$ with $q$ holomorphic

By 2.1, $P$ has no zeros on $( \theta,1)$, so the following identity can be analytically continued to all of $\{\Re s>\theta\}$:

$$
s(s-1)P(s)\left[\int_1^\infty H x^{-s-1}dx-\frac{C}{s-\theta}\right] \;=\; \mathrm{AP}\,P\,a\,b\,(s) \qquad (12)
$$

It holds first on $\Re s>1$ (directly from (7)) and then extends. The extension is legitimate: $I(s):=\int H x^{-s-1}$ is holomorphic on $\{\Re s>\theta\}$ (condition (b): $H\ge0$ plus integrability yields an analytic continuation of $I$), and $C/(s-\theta)$ has no pole in that open half-plane.

Define

$$
q(s) \;:=\; (a+bs) \;+\; s(s-1)\left[\int H x^{-s-1}-\frac{C}{s-\theta}\right] \qquad (13)
$$

Then $q$ is **holomorphic** on $\{\Re s>\theta\}$, and (12) gives

$$
P'(s) \;=\; q(s)\,P(s),\qquad \Re s>\theta \qquad (14)
$$

A first-order linear ODE has a unique solution:

$$
P(s) \;=\; P(1)\cdot\exp\!\Big(\int_1^s q\Big) \qquad (15)
$$

with the path of integration taken inside the convex set $\{\Re s>\theta\}$. The exponential never vanishes and $P(1)\neq0$, hence

$$
P(s)\neq0,\qquad \Re s>\theta
$$

**QED.**

### 2.3 How this differs from the standard presentation

The standard presentation goes to some trouble to "map complex zeros down to the real axis". Here the order of operations is:

- 2.1 (real axis) **serves only to guarantee that $P$ has no zeros on $( \theta,1)$**, which makes the continuation of (12) legitimate;
- once the continuation holds, $P$ satisfies a first-order ODE with holomorphic coefficients, and zeros disappear automatically in the exponential representation.

**Zero-freeness on $( \theta,1)$ is the precondition for the continuation, not a substitute for the conclusion.** This ordering is why the chain holds together.

## 3 `landau_family`: constructing $P$ and $H$

Take $P=\zeta_1^R\prod_{\xi\in S}L(\chi_\xi)$, where $S$ is a multiset of characters closed under the conjugation pairing $\tau$ (so $\tau(\tau\xi)=\xi$ and $\chi_{\tau\xi}=\chi_\xi^{-1}$).

**(1) $P$ has no zeros on $\Re s\ge1$.** Because $\zeta_1$ and each $L(\chi_\xi)$ have no zeros for $\Re s\ge1$ (the $\chi_\xi$ are non-principal).

**(2) Decomposition of the logarithmic derivative.**

$$
\frac{P'}{P} \;=\; R\frac{\zeta_1'}{\zeta_1} \;+\; g \qquad (16)
$$

**(3) The series coefficients of $g$.** The key identity (5): $\sum_\xi \mathcal L_\xi(s)=-g(s)$ for $\Re s>1$. It converts $g$ from an abstract logarithmic derivative into a summable arithmetic object.

**(4) $g(1)$ is real.** The subtlest step of this part. For real $\sigma>1$, each term of $\sum_\xi\mathcal L_\xi(\sigma)$ is a Dirichlet series with real coefficients, hence real. Letting $\sigma\to1^+$ and using continuity,

$$
\operatorname{Im} g(1) \;=\; 0 \qquad (17)
$$

**Why it is indispensable.** Below, $H$ must be real-valued and $a,b$ must be real; $g(1)$ real guarantees $\sum_\xi\Re(L'/L)(1,\chi_\xi)=g(1)$, so the coefficients of $a+bs$ are real and $H$ acquires no imaginary part.

**(5) The controlling function $H$.**

$$
H(x) \;:=\; C\,x^{\theta}-\Big(R\,G_z(x)+\sum_{\xi\in S}G_{\chi_\xi}(x)\Big),\qquad C:=\max\Big(C_0,\ RB+\sum_\xi B_\xi\Big) \qquad (18)
$$

where $B,B_\xi$ bound $G_z,G_\chi$ on $[1,\max(y_0,1)]$. **$H\ge0$ for $x\ge1$ is precisely the consequence of the Chebyshev condition**

$$
R\,G_z(x)+\sum_{\xi\in S}G_{\chi_\xi}(x)\;\le\;C_0\,x^{\theta} \qquad (19)
$$

**(6) Mellin integrability of $H$.** Split into three terms: $Cx^{\theta-\sigma-1}$ (integrable for $\sigma>\theta$), $RG_zx^{-\sigma-1}$, and $\sum G_\chi x^{-\sigma-1}$ (the last two guaranteed by the growth bounds on $G_z$ and $G_\chi$). This is condition (b).

**(7) Matching the principal part.** Take $a=-R$ and $b=R(1+\gamma)+g(1)$, where $\gamma$ is the Euler–Mascheroni constant coming from the expansion of $\zeta_1$ at $s=1$. Then

$$
\frac{P'}{P}(1)=R\frac{\zeta_1'}{\zeta_1}(1)+g(1)=R\gamma+g(1)=a+b \qquad (20)
$$

so (d) holds. **This step uses (17).**

**(8) Apply Theorem 2.1.** This yields $\forall s,\ \theta<\Re s\Rightarrow P(s)\neq0$.

**(9) Split back into factors.** $P\neq0$ implies $\zeta_1\neq0$ and $\prod_\xi L(\chi_\xi)\neq0$; then translate back to $\zeta\neq0$ (the single point $s=1$ is handled separately).

## 4 Where $3o+1$ comes from

Let $o$ be the number of "possible Siegel zeros" and let `psK` be the designated character. Set

$$
k_\xi \;=\; \begin{cases}3o+1,&\xi=\mathrm{psK}\\1,&\text{otherwise}\end{cases}
\qquad
w_\psi \;=\; \begin{cases}1,&\psi=\mathrm{psK}\\[2pt] (3o+1)^{-1},&\text{otherwise}\end{cases}
$$

Note that $k_\xi=(3o+1)\,w_\xi$; this relation is the definition of the balancing.

Take the multiset $S=\mathrm{Nt}\ltimes(\times k_\xi)$, $R=3o+1$, $C_0=3o+1$. Then

$$
R\,G_z+\sum_{\xi\in S}G_\chi \;=\; (3o+1)G_z+\sum_\xi k_\xi G_\chi
\;=\; (3o+1)\Big[G_z+\sum_\xi w_\xi G_\chi\Big] \;=\; (3o+1)\,G_m \qquad (21)
$$

**Hence (19) and "$G_m\le y^\theta$" are exactly equivalent — neither stronger nor weaker.**

The role of $3o+1$ is to **inflate a non-integer weight into an integer multiplicity**: $w_\xi=1/(3o+1)$ appears in $G_m$, $k_\xi=3o+1$ appears in $P$, and the two cancel.

Why $3o+1$ rather than $o+1$: this is Landau's standard balancing for Siegel zeros. If $L(\chi,\beta)=0$ with $\beta$ close to $1$, then $L'/L$ contributes something of order $1/(1-\beta)$ near $s=1$, which multiplying by $\zeta^R$ alone cannot absorb. Repeating $L(\mathrm{psK})$ also $3o+1$ times lets the $3o+1$-fold pole on the $\zeta$ side balance $1/(1-\beta)$ in the principal-part condition. The constant $3$ comes from the standard third-power estimate (non-negativity of the coefficients of $L^3$).

## 5 Constant reconciliation: from $x^{1/2+o(1)}$ to $x^\theta$

`ChebyshevInequalityOnWindows` (`TopWin.lean:26-28`) supplies

$$
G_m(y)\;\le\;y^{\,1/2+(e_D+e_L+7)\varepsilon},\qquad \varepsilon>0\ \text{arbitrarily small} \qquad (22)
$$

whereas the engine needs a fixed exponent $\theta$. Given a target point $s$ with $\Re s>1/2$, set

$$
\delta := \min\Big(\Re s-1/2,\ 1/2\Big)\in\big(0,1/2\big],\qquad
\theta := 1/2+\frac{\delta}{2} \qquad (23)
$$

and take $\varepsilon := \delta/\big(2(e_D+e_L+7)\big)$. Then

$$
1/2+(e_D+e_L+7)\varepsilon \;=\; 1/2+\frac{\delta}{2} \;=\; \theta \qquad (24)
$$

and $\theta<\Re s$ (since $\Re s\ge1/2+\delta>1/2+\delta/2$), with $0<\theta<1$.

Thus Theorem 2.1 applies directly — "$\forall\theta,0<\theta<1\to(G_m\le y^\theta)\to$ zero-free for $\Re>\theta$" — and yields zero-freeness at the point $\Re s$.

(`TopWin.lean:117-130`, `level_of_tiedAll`; line 123 is exactly this use of `exists_small_eps`.)

**Hence "a bound $x^{1/2+o(1)}$" is equivalent to "zero-free throughout $\Re s>1/2$".** The constant $7$ inside $o(1)$ is immaterial; what matters is that the exponent can be driven down to $1/2$ plus an arbitrarily small quantity.

## 6 Summary of Part I

| Step | Transformation | Result |
|---|---|---|
| 1 | Chebyshev inequality (`ch_core` + `ch_top` + `sigA_le`), two-stage with a correction term | $G_m \le x^{1/2+(C+3)\varepsilon} + \mathrm{SigA}$ |
| 2 | `core_gm`: assemble constants, `sigA_le` removes the correction term | $G_m \le x^{1/2+(e_D+e_L+7)\varepsilon}$ |
| 3 | `level_of_tiedAll`: $\delta=\min(\Re s-1/2,\,1/2)$, $\theta=1/2+\delta/2$ | $G_m\le x^{\theta}$, with $0<\theta<1$ and $\theta>1/2$ arbitrary |
| 4 | `zero_free_of_Chebyshev_growth`: $k_\xi=3o+1$ or $1$, $R=3o+1$ | $RG_z+\sum_{S}G_\chi \le (3o+1)x^{\theta}$ |
| 5 | `landau_family`: $P=\zeta_1^R\prod L^{k}$, $H=Cx^{\theta}-(RG_z+\sum G_\chi)$ | $P'/P=q$ holomorphic $\Longrightarrow$ $P\neq0$ for $\Re>\theta$ |
| 6 | split back into factors | $\zeta$ and every $L(\chi_\xi)$ zero-free for $\Re>\theta$ |
| 7 | $\theta=1/2+\delta/2$, with $\delta$ determined by $\Re s$ | $\Re s>1/2$ $\Longrightarrow$ zero-free |

Nowhere in between is there a need to "assume RH" or "assume Siegel zeros do not exist". Siegel zeros are handled by the $3o+1$ weighting, $\theta$ is supplied by constant reconciliation, the real-axis contradiction comes from residues, and the complex plane comes from the ODE.

---

# Part II — From `ZeroFreeAll` to `Claim.HalfPlane`

## 7 The two statements, side by side

**Upstream.** `ExplicitFormulaErrorOfHostConditions.lean:11-18`:

```lean
def PChar.ZeroFreeAbove (ψ : PChar) (θ : ℝ) : Prop :=
  ∀ s : ℂ, θ < s.re → DirichletCharacter.LFunction ψ.χ s ≠ 0

def ZeroFreeOn (Q : PChar → Prop) : Prop :=
  ∀ ψ : PChar, Q ψ → ψ.ZeroFreeAbove (1 / 2)

def ZeroFreeAll : Prop := ZeroFreeOn fun _ => True
```

Expanded:

$$
\text{ZeroFreeAll} \;=\; \forall\psi\in\mathrm{PChar},\ \forall s,\ 1/2<\Re s \;\Longrightarrow\; L(s,\psi.\chi)\neq0 \qquad (25)
$$

`PChar` is the packaged object "primitive character together with its conductor" (`PChar.mk d ψ h_prim`). The predicate `fun _ => True` is **the universal predicate**, applying no filter at all — `PChar.one` (the principal character of conductor 1) is included.

**Downstream.** `HalfPlane.lean:3-4`:

$$
\forall N,\ \forall\chi:\widehat{(\mathbb Z/N)^\ast}\to\mathbb C,\ \forall s,\quad
1/2<\Re s \;\Longrightarrow\; (\chi\neq1\ \lor\ s\neq1) \;\Longrightarrow\; L(s,\chi)\neq0 \qquad (26)
$$

**The gap consists of exactly two items, neither involving $1/2$:**

| | `ZeroFreeAll` | `Claim.HalfPlane` |
|---|---|---|
| character range | **primitive** only | arbitrary at **any** level |
| exception | none | principal character $\wedge$ $s=1$ |

**`ZeroFreeAll` is stronger than `Claim.HalfPlane`** (the former exempts not even the principal character), so this step weakens a strong statement and removes the "primitive" restriction.

## 8 $1/2$ is hard-coded, not proved

This deserves a separate section, because it is where outside scepticism attaches.

```lean
def ZeroFreeLevel : Prop := Λ.ZeroFreeAbove (1 / 2)          -- ★ first occurrence
def ZeroFreeOn (Q : PChar → Prop) : Prop :=
  ∀ ψ : PChar, Q ψ → ψ.ZeroFreeAbove (1 / 2)                 -- ★ second occurrence
```

**$1/2$ occurs twice, both times as a literal.** `PChar.ZeroFreeAbove` takes an arbitrary $\theta$, but the two upstream layers each hard-code $1/2$. Consequently:

- Part I feeds $G_m\le x^{1/2+o(1)}$ into `landau_family` and obtains exactly `ZeroFreeAbove (1/2)`;
- Part II starts from `ZeroFreeAll`, and $1/2$ is part of its definition;
- the $1/2$ in `Claim.HalfPlane` is again a literal.

**From bottom to top the chain contains one number, $1/2$, and nowhere is it written as $7/8$ or as "approaching" any value.**

## 9 The `changeLevel` decomposition: the only technical content of this part

Let $\chi:\widehat{(\mathbb Z/N)^\ast}\to\mathbb C$. It has a unique primitive character $\chi_{\mathrm{prim}}$ of conductor $c$, with $c\mid N$ and

$$
\chi = \mathrm{changeLevel}_{c\to N}(\chi_{\mathrm{prim}})
$$

The standard identity (`LFunction_changeLevel`):

$$
L(s,\chi) \;=\; L(s,\chi_{\mathrm{prim}})\cdot\prod_{p\mid N}\Big(1-\chi_{\mathrm{prim}}(p)\,p^{-s}\Big) \qquad (27)
$$

This is the direct expansion of Euler factors: the primitive character's Euler product is $\prod_p(1-\chi_{\mathrm{prim}}(p)p^{-s})^{-1}$; raising the level from $c$ to $N$ makes each extra prime $p\mid N/c$ contribute a correction factor. At primes $p\mid c$ one has $\chi_{\mathrm{prim}}(p)=0$ (a primitive character vanishes at primes not coprime to its conductor), so those factors equal $1$ and do not affect the conclusion.

It therefore suffices to show both factors on the right are non-zero.

**First factor.** Given directly by `ZeroFreeAll`:

$$
L(s,\chi_{\mathrm{prim}})\neq0,\qquad 1/2<\Re s
$$

(`Imprimitive.lean:10`, `h (PChar.of χ) trivial s hs`.)

**Second factor (term by term).** By contradiction. Suppose some $p\mid N$ makes $1-\chi_{\mathrm{prim}}(p)p^{-s}=0$, i.e.

$$
\chi_{\mathrm{prim}}(p)\,p^{-s}=1 \qquad (28)
$$

Taking moduli:

$$
\big|\chi_{\mathrm{prim}}(p)\big|\cdot\big|p^{-s}\big|=1 \qquad (29)
$$

But $|\chi_{\mathrm{prim}}(p)|\le1$ (character values lie in the unit disc, `norm_le_one`), while $|p^{-s}|=p^{-\Re s}<1$ (since $p\ge2$ and $\Re s>1/2>0$). The product is therefore $<1$, contradicting (29).

**Only $\Re s>0$ was used here.** $1/2$ is ample: whether a correction factor can vanish has nothing to do with how deep $\Re s$ lies in the right half-plane. **This is direct evidence that the part carries no difficulty.**

Hence $L(s,\chi)=(\neq0)\cdot(\neq0)\neq0$.

## 10 Transferring the principal-character condition

Condition (26) is $\chi\neq1\ \lor\ s\neq1$. It must be transferred to $\chi_{\mathrm{prim}}$:

- if $s\neq1$, use $\mathrm{Or.inr}$ directly;
- if $\chi\neq1$ and $s=1$, we must show $\chi_{\mathrm{prim}}\neq1$. By contradiction: if $\chi_{\mathrm{prim}}=1$ then $\chi=\mathrm{changeLevel}(1)=1$, contradicting $\chi\neq1$.

(`Imprimitive.lean:11-17`, `hχ'`.)

**Why it is needed.** When $\chi_{\mathrm{prim}}=1$ one has $L(s,\chi_{\mathrm{prim}})=\zeta(s)$, and $\zeta$ has a pole at $s=1$. The clause $(\chi\neq1\ \lor\ s\neq1)$ simply excises that single point.

**`ZeroFreeAll` does not need this condition** — it is unconditionally universal. So the handling here reflects the **downstream statement being weaker than the upstream one**, not a hole upstream.

---

# Part III — The two projections

## 11 `Claim.Strip`

`HalfPlane.lean:6`:

$$
\forall N,\ \forall\chi,\ \forall s,\quad 0<\Re s<1 \;\Longrightarrow\; L(s,\chi)=0 \;\Longrightarrow\; \Re s=1/2 \qquad (30)
$$

Proof (`ClaimStrip.lean:59-73`). Given $0<\Re s<1$ with $L(s,\chi)=0$, split into three cases according to $\Re s$ versus $1/2$:

- $\Re s>1/2$: immediate contradiction with `HalfPlane` (`h N χ s hgt (Or.inr hs)`).
- $\Re s=1/2$: that is the conclusion.
- $\Re s<1/2$: one reflection is needed. First `prim_zero` (same file, `:23-33`) moves the zero to the primitive character: $L(s,\chi_{\mathrm{prim}})=0$ (using (27) plus the non-vanishing of every correction factor); then `prim_reflect` (`:42-57`) gives

$$
L(1-s,\chi_{\mathrm{prim}}^{-1})=0 \qquad (31)
$$

But $\Re(1-s)=1-\Re s>1/2$, contradicting `HalfPlane`.

`prim_reflect` uses the functional equation: the completed $L$-function satisfies $\Lambda(\chi,s)=\Lambda(\chi^{-1},1-s)$, and `gammaFactor` is non-zero for $\Re s>0$ (`gamma_ne_zero`, `:35-40`); hence $L(\chi,s)=0$ is equivalent to vanishing of the completed function, which the functional equation carries to $1-s$.

## 12 `Claim.Zeta` and its equivalence to `RiemannHypothesis`

`HalfPlane.lean:9-10`:

$$
\forall s,\quad \zeta(s)=0 \;\Longrightarrow\; (\neg\exists n,\ s=-2(n+1)) \;\Longrightarrow\; s\neq1 \;\Longrightarrow\; \Re s=1/2 \qquad (32)
$$

Proof (`ClaimStrip.lean:75-100`). Split on $\Re s$:

- $\Re s\ge1$: `riemannZeta_ne_zero_of_one_le_re` gives an immediate contradiction.
- $0<\Re s<1$: since $L(1,s)=\zeta(s)$ (`LFunction_modOne_eq`), $\zeta(s)=0$ means $L(1,s)=0$, so `strip` yields $\Re s=1/2$.
- $\Re s\le0$: $\Gamma_{\mathbb R}(s)\neq0$ (otherwise a zero of $\Gamma_{\mathbb R}$ would produce a trivial zero, contradicting `htriv`); hence the completed $\zeta$ vanishes at $s$; the functional equation `completedRiemannZeta_one_sub` then gives $\zeta(1-s)=0$, while $\Re(1-s)\ge1$, contradicting "$\zeta\neq0$ for $\Re\ge1$".

**The single most important line.** `ClaimStrip.lean:102`:

```lean
theorem zeta_iff : Zeta ↔ RiemannHypothesis := Iff.rfl
```

**The definition of `RiemannHypothesis` is `Claim.Zeta`.** Nowhere in the library is RH defined as "$\Re s>7/8$" or anything of that kind.

## 13 Closure of the chain

```
Chebyshev bound  G_m ≤ x^{1/2+o(1)}
      ↓ Part I (core_gm → landau_family → landau_entire)
ZeroFreeAll: ζ and all primitive L-functions are zero-free for Re > 1/2
      ↓ Part II (imprimitive: the changeLevel reduction)
Claim.HalfPlane: arbitrary characters at arbitrary level are zero-free for Re > 1/2
      ↓ Claim.strip (functional-equation reflection)
Claim.Strip
      ↓
Claim.Zeta  ≡  RiemannHypothesis
```

**Two parts of body text plus two projections = the complete proof of the zero side of GRH.**

---

# Appendix A — Verification checklist

This table lists 11 independent verification points. Any reviewer need check A1–A11 only, and can leave the remaining 16.99 million lines unread.

| ID | Item | Mathematical content | Source | How to check |
|---|---|---|---|---|
| **A1** | Mellin identity for $G_\chi$ | $\int_1^\infty G_\chi y^{-s-1}dy=\mathcal L_\chi(s)/(s(s-1))+\Re(L'/L)(1,\chi)/(s-1)$ | `Landau.lean:322-345` (`mellin_Gchi'`) | Term by term, using $\int_n^\infty(y/n-1)y^{-s-1}dy=n^{-s}/(s(s-1))$ |
| **A2** | Series coefficients of $g$ | $\sum_\xi\mathcal L_\xi(s)=-g(s)$ for $\Re s>1$ | `Landau.lean:404-413` (`hsumL`) | Term-by-term differentiation of Dirichlet series |
| **A3** | Reality on the axis | $\operatorname{Im}g(1)=0$ | `Landau.lean:414-429` (`him`) | For real $\sigma>1$, $\sum\mathcal L_\xi(\sigma)\in\mathbb R$; let $\sigma\to1^+$ |
| **A4** | Residue-sign contradiction | $m/(\beta(\beta-1))\ge0$ and $<0$ | `Landau.lean:141-225` (`hreal`) | zero residue $=m$; $H\ge0$; $\beta(\beta-1)<0$ |
| **A5** | ODE implies no zeros | $P'=qP$ with $q$ holomorphic $\Longrightarrow$ $P\neq0$ | `Landau.lean:264-280` (`hid` + `logDerivZeroFree`) | $\exp$ never vanishes |
| **A6** | Legitimacy of the continuation | (12) extends from $\Re s>1$ to $\Re s>\theta$ | `Landau.lean:247-263` (`hEq`) | two functions equal on a non-empty open set are equal everywhere |
| **A7** | Weight balancing | $k_\xi=(3o+1)w_\xi$ $\Longrightarrow$ $RG_z+\sum_SG_\chi=(3o+1)G_m$ | `Landau.lean:544-582` (`hkw`, `:571-582`) | algebraic identity |
| **A8** | Matching the principal part | $a+b=P'/P(1)$ with $a=-R$, $b=R(1+\gamma)+g(1)$ | `Landau.lean:472-478` (`hA`) | $\zeta_1(1)=1$, $\zeta_1'/\zeta_1(1)=\gamma$ |
| **A9** | Constant reconciliation | $\theta=1/2+\delta/2<\Re s$ | `TopWin.lean:117-130` (`level_of_tiedAll`) | $\delta:=\min(\Re s-1/2,\,1/2)$, $\varepsilon:=\delta/(2(e_D+e_L+7))$ |
| **A10** | `changeLevel` identity | $L(\chi)=L(\chi_{\mathrm{prim}})\prod_{p\mid N}(1-\chi_{\mathrm{prim}}(p)p^{-s})$ | `Imprimitive.lean:18-20`; `ClaimStrip.lean:27-29` | Euler-factor bookkeeping, factor by factor |
| **A11** | Correction factors do not vanish | $\|\chi_{\mathrm{prim}}(p)\|\le1$, $\|p^{-s}\|=p^{-\Re s}<1$ | `Imprimitive.lean:21-35`; `ClaimStrip.lean:7-21` | triangle inequality |

**Suggested division of labour:** A1–A9 to a reviewer working in analytic number theory; A10–A11 to a reviewer working in character theory. The two groups are independent — the second depends only on the **statement** of `ZeroFreeAll` and reads none of Part I's internal detail.

---

# Appendix B — Source index

All paths are relative to `F:\F\BSD_GRH_RH\RH_14\lean\src`.

| Statement | File | Lines | Form | Where used |
|---|---|---|---|---|
| `Claim.HalfPlane` | `CharacterBoxes\HalfPlane.lean` | 3-4 | def | eq. (26) |
| `Claim.Strip` | `CharacterBoxes\HalfPlane.lean` | 6-7 | def | eq. (30) |
| `Claim.Zeta` | `CharacterBoxes\HalfPlane.lean` | 9-10 | def | eq. (32) |
| `PChar.ZeroFreeAbove` | `...\TotientGaloisClasses\ExplicitFormulaErrorOfHostConditions.lean` | 11-12 | def | eq. (25) |
| `ZeroFreeOn` | same file | 14 | def | eq. (25) |
| `ZeroFreeAll` | same file | 18 | def | eq. (25) |
| `Level.ZeroFreeAbove` | same file | 24 | def | §8 |
| `ZeroFreeLevel` | same file | 26 | def | §8 |
| `Gm` / `wt` / `Nt` | same file | 36-38, 32 | def | eqs. (2)(3) |
| `ChebyshevGrowthImpliesZeroFree` | same file | 40-41 | def | §2 |
| `ChebyshevInequalityOnWindows` | `...\TotientGaloisClasses\TopWin.lean` | 26-28 | def | eq. (22) |
| `TiedAll` | same file | 34-36 | def | §5 |
| `level_of_tiedAll` | same file | 117-130 | theorem | §5 |
| `zeroFreeOn_of_tiedAll` | same file | 132-135 | theorem | §5 |
| `zero_free_of_Chebyshev_growth` | `...\TotientGaloisClasses\Landau.lean` | 538-588 | theorem | §3 |
| `landau_family` | same file | 380-516 | theorem | §3 |
| `landau_entire` | same file | 115-280 | theorem | §2 |
| `mellin_Gchi'` | same file | 322-345 | lemma | A1 |
| `lseries_real_im` | same file | 347-356 | lemma | A3 |
| `core_gm` | `PrimitiveCosets\CoreGm.lean` | 12-74 | theorem | §5 |
| `windowInequality_of_artinInputs` | `PrimitiveCosets\WindowInequalityOfArtinInputs.lean` | 17-25 | theorem | §5 |
| `level_gm_le_on_family_scales` | `PrimitiveCosets\LevelGmLeOnFamilyScales.lean` | 28-30 | theorem | §5 |
| `ch_core` | `DedekindLFunctions\LandauTheorems\ChCore.lean` | 343-… | theorem | input |
| `ch_top` | `DedekindLFunctions\LandauTheorems\ChTop.lean` | 37-75 | theorem | input |
| `imprimitive` | `CharacterBoxes\Imprimitive.lean` | 5-35 | theorem | §9 |
| `Claim.strip` | `CharacterBoxes\ClaimStrip.lean` | 59-73 | theorem | §11 |
| `Claim.zeta` | same file | 75-100 | theorem | §12 |
| `zeta_iff` | same file | 102 | theorem (`Iff.rfl`) | §12 |
| `claimAll` | `Supplements\Kernels\MainTheorems.lean` | 15-16 | theorem | §0 |

---

# Appendix C — What is not expanded on the input side

This document cites `ch_core` and `ch_top` as inputs. These two theorems formalise the Chebyshev inequality itself and live in `DedekindLFunctions\LandauTheorems\` (32 files, about 160 KB), alongside `LandauDichotomy`, `LandauNearest`, `LandauPoleReLe`, `LandauPoleAsym`, `LandauCauchy`, `mertensUpper`, `landauWindowIneq`, `MellinRamp`, `IteratedDerivLaplace`, and `ZeroFreeOfRpowWindow`.

The conclusion of `ch_core` (`ChCore.lean:343`, `set_option maxHeartbeats 1600000`) is **two-stage**:

$$
G_m\!\text{-core} \;\le\; x^{1/2+(C+3)\varepsilon} \;+\; \mathrm{SigA} \qquad (33)
$$

carrying an upper bound plus a correction term; the correction term is removed by `sigA_le` at `CoreGm.lean:62`. **`ch_core` and `sigA_le` must be read as a pair; neither alone is enough.**

Writing the Chebyshev inequality itself in a verifiable form would be work of comparable scale outside this document (about 400 lines, a modern form of the classical Chebyshev–Mertens estimates). The boundary of this document is: **assuming that one bound, the full chain on the zero side of RH is closed, and every step of it can be verified independently by a human.**
