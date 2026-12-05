# QRH 项目去留决策备忘

**编制日期**：2026-11-25
**审计对象**：`F:\F\BSD_GRH_RH\RH_14\lean`（Alpöge–Claude 2026-11-20 宣布的黎曼猜想 Lean 形式化证明本地镜像，源码 175,190 个 `.lean`）
**决策问题**：在 Alpöge 宣布「RH 已证」之后，我们的 QRH 项目是否继续投入、投入到哪里。
**依据**：本文第 1、2 节全部可由附录命令复现；第 3 节为情形分析，属推理；第 4、5 节为建议，需拍板。

---

## 0. 结论摘要

1. **RH 是否被证，取决于一件 Lean 查不到的事**——158 条形式化「文献定理」与原文是否一致。形式化只能保证 `命题 A → 命题 B` 的推理正确，不能保证 `命题 A` 就是那篇论文的定理。
2. **但 QRH 的去留不取决于这个悬案**。两条路线完全不重叠：Alpöge 走 automorphic/Langlands 文献组装，QRH 走 BGS–Lamzouri 二次矩。三种情形下 QRH 都有位置，区别只在定位。
3. **建议：继续，但换靶子。** 停止在「α 参数化机制」上继续挖掘（那条线已经见底，见 `ProbeAlpha` 实验），把资源集中到 `SizeWindows` 的 \(1/2\) 处存在性构造——这是 QRH 唯一同时满足「独立于 Alpöge」「可独立复核」「可能是新数学」的靶点。
4. **设停损判据**（第 5 节 M3）：若在 9 个月内对 \(1/2\) 处存在性没有任何结构性进展，QRH 降级为「理论框架研究」，不再以「证明 RH」为立项目标。

---

## 1. 审计依据（本机可复现）

### 1.1 全库静态扫描

对 175,190 个 `.lean` 做文本级扫描（`scan_sorry.py`）：

| 项 | 计数 |
|---|---|
| 文件 | 175,190 |
| `sorry` | **0** |
| `axiom` | **0** |
| `admit` | **0** |
| `opaque` / `constant` | **0** |
| `@[extern]` / `implemented_by` | **0** |

结论：**文本层不存在任何显式或隐式的未证占位**。这一点必须承认——不是「藏了 sorry」。

补充说明：本机 `.lake\build\lib\lean` 只有 175 个 olean，`Main.olean` / `MainTheorems.olean` / `MainConclusion.olean` 均不存在，且本机无 `git`、库未构建，**因此本机无法复现编译核验**。社区层面「形式化核验通过」的说法，我们掌握的是报道转述，不是原件核验报告。这一条在情形 D 里单独标注。

### 1.2 主链结构（逐文件核实）

```
Main.lean:4                              theorem riemannHypothesis : RiemannHypothesis := rhOfAll
Supplements\Kernels\MainTheorems.lean:9  theorem rhOfAll : RiemannHypothesis := Formalism.VW.rh_of_every allChi
Supplements\Kernels\MainTheorems.lean:7  theorem allChi : UpperTheory.EveryCharacter := UpperTheory.FinalTheorems.everyCharacter
...\CharacterBoxes\MainConclusion.lean:10  theorem everyCharacter : EveryCharacter
                                            := everyCharacter_of_row Gal.Int.galoisLocalGlobalStrong_recParameter
...\CharacterBoxes\MainConclusion.lean:7   theorem everyCharacter_of_row (h : GalStar.Row0b recT) : EveryCharacter
                                            := LiteratureTheorems.every_character_of_literature_of_vWin ⟨h, recTExists, h⟩ (One.vwin_of_row h)
...\IntegralStructures\RowSrc.lean:6       theorem galoisLocalGlobalStrong_recParameter : GalStar.Row0b recT
                                            := galoisRepresentations_of_thetaLift TP.K.tLiftK
Formalism\GammaFactorNonvanishing\CritLine.lean:29  theorem rh_of_every (h : EveryCharacter) : RiemannHypothesis
```

`EveryCharacter`（`CharacterBoxes\EveryCharacter.lean:13-14`）是真 `def : Prop`，强度为 GRH-L：

```
∀ N [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
  1/2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0
```

形态是**无假设证明**（顶层无 `variable` 参数化），数学上是 `local-global 强互推 → GRH_L → RH` 的文献组装路线。

---

## 2. 本次核心新证据：196 个文献引理的分类

### 2.1 分类统计

对 `Development\AutomorphicArithmetic\ThetaCorrespondence\ThetaPairLifts\ThirdPlaceSeries\EveryCharacterOfLiteratureOfVWin.lean` 中全部 196 个被调用的文献名，按短名在全库索引（1,005,865 条声明 / 709,365 个短名）中定位其转发目标，再判定目标的声明种类：

| 目标种类 | 数量 | 判定 |
|---|---|---|
| `theorem`（有证明体） | **158** | 真证明 |
| `def : Prop` | **0** | — |
| `MISSING`（短名未解析） | 36 | 聚合名/字段投影/短名歧义，待逐个定性 |
| 正则误抓（非文献引理） | 2 | `trivial`、`Roots.field` |

**最关键的一行是 `def : Prop` = 0。** 这意味着：这批「文献结论」里没有一个是「只声明命题、不给出证明」的空壳。每一条 `xxx_of_literature` 都转发到一条带 `:= by` 或 `:= 某定理` 的 `theorem`。

抽几条看形态：

| 包装名 | 转发目标 | 形态 |
|---|---|---|
| `fargues_exact_of_literature` | `Lit.farguesExact` | 无参定理 |
| `bloch_kato_local_of_literature` | `Lit.blochKatoLocal` | 无参定理 |
| `zarhin_statement` | `HtPt.Narrow.zarhin` | `(hD : DualAbelianScheme) : …` 条件定理 |
| `grothendieck_deformation_of_literature` | `GrothendieckDeformation_of_lifting` | `(P : AbelianDeRham) (L : AbelianLifting) : …` 条件定理 |
| `local_langlands_gl_recT_exists_of_literature` | `One.M.New.llOf_alt` | `RecTExists → LocalConverseGL → DepthZeroInduction → …` 条件定理 |

条件定理（带参数）不是假设拼接，是「若 A 成立则 B」，条件由上游提供并逐级可追。

### 2.2 据此修正前一轮定性

前几轮我们怀疑「`OpenLiteratureStatements` 只有 3 个字段却撑起 30+ 个 `published_results_*`，所以是假设拼接」。**这条判断现在撤回。**

`OpenLiteratureStatements`（`:215-218`）确认只有 3 个字段：

```
structure OpenLiteratureStatements : Prop where
  caraianiLocalGlobalDual  : UpperTheory.One.M.Row
  localLanglandsExists     : UpperTheory.Zero.LLC.RecTExists
  galoisRepOfPolarizedPairLit : UpperTheory.One.M.Row
```

它是**入口处的控制点**，`O` 在多数包装定理里是 unused parameter。真正承载内容的是 `GlobalTheory.Published.*` 命名空间下那 158 条 `theorem`。

也就是说：`_holds` 系列是「文献结论定理化」的命名习惯 + 改名转发（`ProvedMore.lean:52-53`、`:76-77` 已核实），不是占位。`LogDerOne`（`AutomorphicForms₂\LogDerOne.lean:12-15`）本身是真命题。

### 2.3 158 条 theorem 清单（完整）

> 列名：「包装名」为 `EveryCharacterOfLiteratureOfVWin.lean` 中的调用名；「转发目标」为全库索引定位到的声明短名。全部已确认目标声明种类为 `theorem`。

| # | 包装名 | 转发目标 |
|---|---|---|
| 1 | `abelian_de_rham_of_literature` | `DualRT.abelianDeRham` |
| 2 | `abelian_lifting_of_literature` | `GlobalTheory.abelianScheme_hom_lifting_nilpotent_dividedPowers` |
| 3 | `algebraic_character_wd_of_literature` | `Lit.CharWD.algebraicCharacterWD` |
| 4 | `ar_calc_of_literature` | `ArakelovDirectHeights.arCalc_direct` |
| 5 | `ar_degree_of_literature` | `Prw.arDegree_of` |
| 6 | `arith_hilbert_samuel_of_literature` | `arithHilbertSamuel_of_principalisation` |
| 7 | `automorphic_forms_finite_gl_of_literature` | `automorphicFormsFiniteGL` |
| 8 | `base_change_definite_unitary_group_of_literature` | `BaseChangeIdentities.definiteN_of` |
| 9 | `base_change_isobaric` | `BaseChangeIdentities.baseChangeN` |
| 10 | `bernstein_unitary_product_irreducible_of_literature` | `RgUd.All.bernsteinUnitaryProductIrreducible` |
| 11 | `bernstein_zelevinsky_finiteness_of_literature` | `Prw.bernsteinZelevinskyFiniteness_holds` |
| 12 | `bhatt_scholze_integral_of_literature` | `BSP.bhattScholzeIntegral` |
| 13 | `bloch_kato_local_of_literature` | `Lit.blochKatoLocal` |
| 14 | `borel_casselman_of_literature` | `Stage1.PM.borelCasselman` |
| 15 | `casselman_wallach_of_literature` | `CWB.casselmanWallach` |
| 16 | `cheb_of_literature` | `Published.cheb_holds` |
| 17 | `chow_form_exists_of_literature` | `Published.chowFormExists_holds` |
| 18 | `clozel_cohomological_of_literature` | `Rg.Cz.clozelCohomological` |
| 19 | `clozel_purity_of_literature` | `Lit1.ClozelPurity.clozelPurity` |
| 20 | `cm_curve_good_outside_prime_st_of_literature` | `Published.cmCurveGoodOutsidePrime` |
| 21 | `complex_multiplication_j_st_of_literature` | `CompanionTheory.Published.complexMultiplicationJ` |
| 22 | `cusp_bounded_of_literature` | `Stage1.PM.cuspBounded` |
| 23 | `cusp_decay_sobolev_of_literature` | `Stage1.PM.cuspDecaySobolev` |
| 24 | `cusp_trace_class_of_literature` | `Prw.cuspTraceClass_of` |
| 25 | `cuspidal_mirabolic_of_literature` | `cuspidalMirabolic_holds` |
| 26 | `cuspidal_multiplicity_one_of_literature` | `jumpWindows.cuspidalMultiplicityOne` |
| 27 | `cuspidal_spectrum_gl_of_literature` | `RfCs.cuspidalSpectrumGL` |
| 28 | `cycle_heights_of_literature` | `ArakelovDirectHeights.cycleHeights_direct` |
| 29 | `de_rham_pot_semistable_of_literature` | `deRham_potentiallySemistable` |
| 30 | `deligne_ribet_of_literature` | `PfDR.deligneRibet_holds` |
| 31 | `depth_zero_support_of_literature` | `SmGL.depthZeroSupport` |
| 32 | `discrete_series_classification_of_literature` | `RgExh.discreteSeriesClassification` |
| 33 | `discrete_series_cover_exists_of_literature` | `RgDs.B.discreteSeriesCoverExists` |
| 34 | `discrete_series_cover_of_literature` | `RgExh.discreteSeriesCover` |
| 35 | `discrete_series_exists_of_literature` | `RgDs.B.discreteSeriesExists` |
| 36 | `discrete_series_hermitian_unique_of_literature` | `Prw.discreteSeriesHermitianUnique_holds` |
| 37 | `discrete_series_lowest_k_type_of_literature` | `Prw.discreteSeriesLowestKType_holds` |
| 38 | `discrete_series_upq_exists_of_literature` | `RgDs.B.discreteSeriesUpqExists` |
| 39 | `dixmier_malliavin_factorisation_of_literature` | `dixmierMalliavinFactorisation_fromLibrary` |
| 40 | `doubling_method` | `ResidueKilled.dm_of_two` |
| 41 | `dual_abelian_scheme_of_literature` | `dualAbelianScheme` |
| 42 | `eis_bl_of_literature` | `RgEis.Hd.eisBL` |
| 43 | `ellipticMainTheoremCM'` | `Prw.ellipticMainTheoremCM_holds` |
| 44 | `ess_square_integrable_segments_of_literature` | `Exh.essSquareIntegrableSegments_of_seg` |
| 45 | `every_character_of_literature_of_vWin` | `Lit.every_character_of_theta_integrals_local_matching` |
| 46 | `fargues_exact_of_literature` | `Lit.farguesExact` |
| 47 | `flath_factorisation_of_literature` | `Prw.flathFactorisation_of` |
| 48 | `flath_tensor_product_of_literature` | `Rg.Fl.B.flathTensorProduct` |
| 49 | `formal_algebraisation_of_literature` | `FormalThickening.formalAlgebraisation` |
| 50 | `formal_degree_compact_dual_of_literature` | `RgFd.B.formalDegreeCompactDual` |
| 51 | `gelfand_kazhdan_dual_of_literature` | `JMult1.gelfandKazhdanDual_of_rigidity` |
| 52 | `generic_unitary_dual_gl_of_literature` | `Gud.Fin.genericUnitaryDualGL_holds` |
| 53 | `generic_unlinked_gl_of_literature` | `RgGu.genericUnlinkedGL_of_segRep2` |
| 54 | `geometric_restriction_filtration_of_literature` | `geometricLemmaFiltration_holds` |
| 55 | `geometric_restriction_of_literature` | `CompanionTheory.GeoLink.geometricLemma` |
| 56 | `gk_globalisation_of_literature` | `gkGlobalisation_holds` |
| 57 | `gl_howe_duality_of_literature` | `Stage1.PM.gLHoweDuality` |
| 58 | `global_artin_reciprocity_of_literature` | `globalArtinReciprocity_holds` |
| 59 | `global_euler_char_of_literature` | `Lit1.GEN.globalEulerChar_full` |
| 60 | `global_finiteness_of_literature` | `Lit1.GF.globalFiniteness` |
| 61 | `good_chern_weil_of_literature` | `GoodMetric.goodChernWeil` |
| 62 | `green_cuspidal_of_literature` | `Stage1.PM.greenCuspidal` |
| 63 | `green_regular_characters_of_literature` | `Stage1.PM.greenRegularCharacters` |
| 64 | `green_series_st_of_literature` | `Prw.greenSeriesSt_of` |
| 65 | `greenberg_wiles_of_literature` | `Lit.greenbergWiles` |
| 66 | `grothendieck_deformation_of_literature` | `Published.grothendieckDeformation_of_lifting` |
| 67 | `grothendieck_ring_polynomial_of_literature` | `Groth.grothendieckRingPolynomial_of_seg` |
| 68 | `harish_chandra_analyticity_of_literature` | `CompanionTheory.Hypotheses₂.harishChandra_analyticity_density` |
| 69 | `harish_chandra_modules_of_literature` | `Stage1.PM.harishChandraModules` |
| 70 | `hasse_norm_st_of_literature` | `QNorm.hasseNormSt` |
| 71 | `heckeTateFunctionalEquation'` | `Top.heckeTateFE` |
| 72 | `hecke_l_adic_character_above_of_literature` | `HeckeAboveBridge.heckeLAdicCharacterAbove_of_potSemistable` |
| 73 | `hecke_l_adic_character_crystalline_of_literature` | `Lit.heckeLAdicCharacterCrystalline_of_deRham` |
| 74 | `hecke_l_adic_character_de_rham_of_literature` | `Lit.heckeLAdicCharacterDeRham` |
| 75 | `hecke_l_adic_character_of_literature` | `GlobalArtinReciprocity.heckeLAdicCharacter` |
| 76 | `hecke_l_entire_and_nonzero_at_one_of_literature` | `Stage1.PM.heckeLEntireAndNonzeroAtOne` |
| 77 | `hecke_l_partial_continuation_of_literature` | `Stage1.PM.heckeLPartialContinuation` |
| 78 | `hermitian_hasse_principle_of_literature` | `Stage1.PM.hermitianHassePrinciple` |
| 79 | `hermitian_local_global_of_literature` | `Stage1.PM.hermitianLocalGlobal` |
| 80 | `hilbertClassFieldJ'` | `Laid.hcfj_holds` |
| 81 | `holomorphic_discrete_series_of_literature` | `HolDS.holomorphicDiscreteSeries_holds` |
| 82 | `howe_duality_real_of_literature` | `howeDualityReal_holds` |
| 83 | `ideal_invariants_one_orbit_st_of_literature` | `Prw.idealInvariantsOneOrbitSt_holds` |
| 84 | `induced_simple_lowest_alcove_of_literature` | `Alc.inducedSimpleLowestAlcove` |
| 85 | `irreducible_admissible_gl_of_literature` | `Tls2.BZGL.irreducibleAdmissibleGL_top` |
| 86 | `jacquet_shalika_of_literature` | `AdelicQuotientData.jacquetShalika` |
| 87 | `jacquet_shalika_rigidity_of_literature` | `AdelicQuotientData.jacquetShalikaRigidity` |
| 88 | `join_out_of_literature` | `JoinFun.joinOut_of_five` |
| 89 | `k_finite_vectors_unitary_of_literature` | `KFinLinkPort.kFiniteVectors_irreducibleUnitary_unitaryGroupPQ` |
| 90 | `kawamata_viehweg_of_literature` | `KVFromPair.kawamataViehweg_of_nadelVanishingPair` |
| 91 | `kudla_splitting_split_unitary_of_literature` | `kudlaSplittingSplitUnitary` |
| 92 | `langlands_exhaustion_gl_of_literature` | `Exh.langlandsExhaustionGL_of_seg` |
| 93 | `langlands_multisegments_of_literature` | `Exh.langlandsMultisegments_of_seg` |
| 94 | `linnik_of_literature` | `Lit.linnik` |
| 95 | `localEulerChar_alt_alt` | `Laid.loceuler_holds` |
| 96 | `local_converse_gl_of_literature` | `sglob.LConv.localConverseGL` |
| 97 | `local_euler_char_k_of_literature` | `LocalTateOrthogonality.Gcoh.top_euler` |
| 98 | `local_finiteness_k_of_literature` | `LocalTateOrthogonality.Gcoh.top_locfin` |
| 99 | `local_finiteness_of_literature` | `Laid.locfin_holds` |
| 100 | `local_langlands_gl_recT_exists_of_literature` | `One.M.New.llOf_alt` |
| 101 | `local_tate_duality_k_of_literature` | `LocalTateOrthogonality.Gcoh.top_tate` |
| 102 | `local_tate_duality_of_literature` | `LocalDualityAll.localTateDuality` |
| 103 | `logDerivOne` | `LogDerOneProof.logDerOne_holds` |
| 104 | `metaplectic_representation_of_literature` | `metaplecticRepresentation_holds` |
| 105 | `moy_prasad_jacquet_iso_of_literature` | `Prw.moyPrasadJacquetIso_holds` |
| 106 | `nadel_vanishing_and_non_klt_divisor_of_literature` | `NSI.nadelVanishingAndNonKltDivisor` |
| 107 | `nef_numerics_of_literature` | `nefNumerics_outright` |
| 108 | `nef_rr_of_literature` | `Tls2.Nef.nefRR` |
| 109 | `pair_u_of_literature` | `GalS.field_of_starFull_alt` |
| 110 | `partial_zeta_functional_equation_of_literature` | `Prw.partialZetaFunctionalEquation_holds` |
| 111 | `poincare_lelong_inv_of_literature` | `Tls2.Pl.poincareLelongInv` |
| 112 | `point_separation_pair_of_literature` | `NSI.pointSeparationPair` |
| 113 | `poitou_tate_normalised_of_literature` | `Lit1.PTN.poitouTateNormalised_holds` |
| 114 | `principal_polarisation_one_section_of_literature` | `AbLaw.principalPolarisation_unique_section` |
| 115 | `principalisation_char_zero_of_literature` | `ResPlug.WeightsCompactStabilizer.principalisationCharZero_closed` |
| 116 | `principalisation_of_literature` | `ResPlug.WeightsCompactStabilizer.principalisation_closed` |
| 117 | `prismatic_dieudonne_hodge_of_literature` | `Lit.prismaticDieudonneHodge` |
| 118 | `quadratic_class_field_theory_of_literature` | `Stage1.PM.quadraticClassFieldTheory` |
| 119 | `radford_shuffle_polynomial_of_literature` | `Stage1.PM.radfordShufflePolynomial` |
| 120 | `rallis_inner_product_convergent_of_literature` | `Lit.Rallis.RallisIPProof.rallis_of_dm` |
| 121 | `ray_character_artin_of_literature` | `Published.GlobalArtinReciprocity.rayCharacterArtin` |
| 122 | `ray_class_field_st_of_literature` | `Stage1.PM.rayClassFieldSt` |
| 123 | `real_metaplectic_representation_of_literature` | `Stage1.PM.realMetaplecticRepresentation` |
| 124 | `resolution_char_zero_of_literature` | `Resplug.ResolutionBlowup.resolutionCharZero` |
| 125 | `schur_orthogonality_square_integrable_of_literature` | `Stage1.PM.schurOrthogonalitySquareIntegrable` |
| 126 | `segment_representation_of_literature` | `RgGu.segmentRepresentation` |
| 127 | `semi_abelian_hom_extension_of_literature` | `semiAbelianHomExtension_holds` |
| 128 | `semi_abelian_lie_seminegative_of_literature` | `Nef.semiAbelianLieSeminegative` |
| 129 | `serre_holomorphic_sections_of_literature` | `Published.serreHolomorphicSections_holds` |
| 130 | `siegelWeilU_unitary_convergent_of_literature` | `CompanionTheory.SW.siegelWeilUnitaryConvergent` |
| 131 | `siegel_eisenstein_continuation_of_literature` | `RgEis.Sp.Hd.siegelEisensteinContinuation` |
| 132 | `siegel_klingen_deligne_ribet_of_literature` | `Prw.siegelKlingenDeligneRibet_of` |
| 133 | `siegel_set_unitary_of_literature` | `Lit.siegelSetUnitary_of_core` |
| 134 | `siegel_toroidal_integral_of_literature` | `siegelToroidalIntegral_holds` |
| 135 | `siegel_weil_std_of_literature` | `SiegelWeilFormula.Fin.siegelWeilStd` |
| 136 | `siegel_weil_unitary_convergent_of_literature` | `Lit.Sw47.convergent` |
| 137 | `square_integrable_segment_of_literature` | `Prw.squareIntegrableSegment_of` |
| 138 | `standard_cosocle_gl_of_literature` | `Exh.standardCosocleGL_of_seg` |
| 139 | `standard_functors_finite_length_of_literature` | `Tls2.BZGL.standardFunctorsFiniteLength_top` |
| 140 | `stone_von_neumann_of_literature` | `Stage1.PM.stoneVonNeumann` |
| 141 | `strong_approx_su_of_literature` | `StrongApproxSUProof.strongApproxSU` |
| 142 | `tempered_product_of_square_integrable_of_literature` | `Lit.Cas.temperedProduct` |
| 143 | `theta_integrals_agree_and_local_matching_of_literature` | `ThKR.theoremK_head2` |
| 144 | `theta_rational_invariance_of_literature` | `Stage1.PM.thetaRationalInvariance` |
| 145 | `toroidal_compactification_of_literature` | `toroidalCompactification_holds` |
| 146 | `toroidal_for_fan_ks_of_literature` | `TorKSField.toroidalForFanKS` |
| 147 | `totally_disjoint_product_irreducible_of_literature` | `CompanionTheory.Hypotheses₂.totallyDisjointProductIrreducible_of_parts` |
| 148 | `unitary_irreducible_admissible_of_literature` | `CompanionTheory.Rg.Fl.B.unitaryIrreducibleAdmissible` |
| 149 | `unramified_orthogonality_of_literature` | `unramifiedOrthogonality_holds` |
| 150 | `vol_ge_of_literature` | `VolBr.volGe_of_hilbertSamuel` |
| 151 | `vol_nef_of_literature` | `Published.ArithHilbertSamuel.volNef` |
| 152 | `weber_ray_field_st_of_literature` | `Prw.weberRayFieldSt_holds` |
| 153 | `weil_representation_exists_of_literature` | `Lit.weilRepresentationExists_pair` |
| 154 | `weil_siegel_formula_unitary_of_literature` | `Lit.Sw47.weilUnitary` |
| 155 | `weil_theta_convergence_of_literature` | `Lit.weilThetaConvergence` |
| 156 | `weyl_branching_of_literature` | `Stage1.PM.weylBranching` |
| 157 | `zarhin_statement` | `HtPt.Narrow.zarhin` |
| 158 | `zelevinsky_polynomial_ring_of_literature` | `Prw.zelevinskyPolynomialRing_of` |

### 2.4 36 条 MISSING 清单

「MISSING」指：该调用名在原文中的出现位置，脚本按正则提取到的转发目标短名在全库索引里没有唯一命中。**这 36 条不等于缺口**，需逐条回查原文区分三种情况：

| # | 调用名 | 脚本抓到的目标 | 类型 |
|---|---|---|---|
| 1 | `OpenLiteratureStatements` | `(?)` | `structure : Prop`，非 MISSING，脚本未收录 structure |
| 2 | `ab_mul_n_st_of_literature` | `GlobalTheory.abMulN_holds` | 目标名带 `_holds`，可能定义在别处 |
| 3 | `bhatt_scholze_crystalline_lattices_of_literature` | `(?)` | 跨行类型，正则未捕获 |
| 4 | `brauer_degree_zero_of_literature` | `(?)` | 跨行类型 |
| 5 | `carU_above_l_of_literature` | `(?)` | 跨行类型 |
| 6 | `carU_local_global_of_literature` | `(?)` | 跨行类型 |
| 7 | `chebotarev_degree_one_of_literature` | `(?)` | 跨行类型 |
| 8 | `chevalley_units_of_literature` | `(?)` | 跨行类型 |
| 9 | `cusp_decay_bound_of_literature` | `(?)` | 跨行类型 |
| 10 | `cusp_forms_bounded_gl_of_literature` | `UpperTheory.V.Af.cuspSpectrumGL.2.2` | 字段投影写法 |
| 11 | `cusp_rapid_decay_of_literature` | `(?)` | 跨行类型 |
| 12 | `cusp_u_of_literature` | `(?)` | 跨行类型 |
| 13 | `depth_zero_induction_of_literature` | `(?)` | 跨行类型 |
| 14 | `depth_zero_jacquet_injective_of_literature` | `(?)` | 跨行类型 |
| 15 | `fontaine_bcris_of_literature` | `(?)` | 跨行类型 |
| 16 | `grothendieck_messing_of_literature` | `GlobalTheory.Published.GrothendieckDeformation.grothendieckMessing` | 嵌套命名空间，索引键不含该全名 |
| 17 | `harish_chandra_finite_of_literature` | `PositivityTheory.RgHf.harishChandraFinite` | 目标文件可能不在索引范围内 |
| 18 | `hecke_l_adic_parameter_above_of_literature` | `(?)` | 跨行类型 |
| 19 | `ht_card_of_literature` | `(?)` | 跨行类型 |
| 20 | `l2_extension_log_canonical_of_literature` | `GlobalTheory.l2ExtensionLogCanonical` | 目标名不在索引 |
| 21 | `landherr_st_of_literature` | `(?)` | 跨行类型 |
| 22 | `literature_automorphy` | `(?)` | 聚合名，非单一定理 |
| 23 | `literature_cohomology` | `(?)` | 聚合名 |
| 24 | `literature_local` | `(?)` | 聚合名 |
| 25 | `literature_nonexistence` | `(?)` | 聚合名 |
| 26 | `local_langlands_recT_exists_of_literature` | `O.localLanglandsExists` | 直接用 `O` 字段，非独立声明 |
| 27 | `published_results_analytic` | `(?)` | 聚合名（`O` 的组件） |
| 28 | `published_results_arithmetic` | `(?)` | 聚合名 |
| 29 | `published_results_eigen` | `(?)` | 聚合名 |
| 30 | `published_results_first` | `(?)` | 聚合名 |
| 31 | `published_results_local` | `(?)` | 聚合名 |
| 32 | `regular_algebraic_purity_of_literature` | `(?)` | 跨行类型 |
| 33 | `semistable_reduction_st_of_literature` | `GlobalTheory.SS.semistableReductionSt` | 目标名不在索引 |
| 34 | `unlinked_product_irreducible_of_literature` | `(?)` | 跨行类型 |
| 35 | `unramified_doubling_gl_of_literature` | `(?)` | 跨行类型 |
| 36 | `weil_representation_unitary_pair_of_literature` | `(?)` | 跨行类型 |

**重要限定：** 这 36 条的 `theorem` 目标是「有证明体的声明」这一事实，**目前只是分类脚本未捕获，不是已核实**。其中 22 条属于「跨行类型正则未命中」，属脚本缺陷，不代表代码缺口；剩下 14 条（#2、#10、#16、#17、#20、#26、#33 及 5 个 `published_results_*`、4 个 `literature_*`）需逐条回查原文才能定性。这一项是本文最需要后续补的洞。

### 2.5 2 条正则误抓

| 包装名 | 脚本抓到 | 实情 |
|---|---|---|
| `siegel_eisenstein_simple_pole` | `def trivial` | `UnitaryHeckeCharacterIdele.lean` 中的 `def trivial (E) [Field E] … : UnitaryHeckeChar E`，与文献无关，正则误抓 |
| `siegel_weil_unitary_schrodinger_of_literature` | `def Roots.field` | `RootValueClassBasis.lean` 中的 `def Roots.field (R : Roots rk B Ω) : IntermediateField E Ω`，同名冲突，正则误抓 |

两条都需回查原文确认真实转发目标，但不影响「`def : Prop` = 0」这一结论（它们不是 `def : Prop`）。

### 2.6 定性结论

**这条链的形态是「文献结果的形式化复现」，不是「假设拼接」。**

证据链：

1. 196 个文献包装里，158 个转发到 `theorem`，0 个转发到 `def : Prop`；
2. 全库 0 `sorry` / 0 `axiom` / 0 `opaque` / 0 `extern`，因此那 158 条 `theorem` 的证明体必须真的证出，或继续向下转引到别的 `theorem`；
3. 顶层 `riemannHypothesis` 无参数化假设，形态是「无假设证明」；
4. `Hypotheses₂` 这一命名虽可疑，但其成员（如 `harishChandra_analyticity_density`、`totallyDisjointProductIrreducible_of_parts`）在这 158 条里以 `theorem` 形态出现，不是 `structure` 字段引用。

**因此，此前「3 字段撑 30+ 结果 ⇒ 假设拼接」的判断撤回。**

---

## 3. 三种（四种）情形分析

前提：Lean 核验能保证「158 条命题 → RH」这段推理无误。它**不能**保证「158 条命题 ≡ 158 篇文献的定理」。所有情形都从这个缝里长出来。

### 情形 A：Alpöge 成立（文献解读全对，核验无误）

- RH 被证。数学史级别事件，2026-11-20 之后不可逆。
- 对 QRH 的影响：**「第一个证明 RH」这个位置已经没了。** 这一点必须认清，不能自我安慰。
- QRH 剩余价值：
  - 丘成桐明确表态「希望黎曼猜想的证明能很快让其他专家找出不同方法」——**异源的第二个证明在这个评价体系里仍然值钱**，不是安慰奖；
  - QRH 的常数机制、A5 特征标、Ih 群几何作为独立理论框架，与「证明 RH」是两件事，前者不因后者被证而失效；
  - 我们的 158 条清单本身可以成为**外部审计材料**——如果 QRH 团队先于数学界完成对 158 篇文献的抽样复核，那是实打实的贡献。
- 结论：**继续**，但产出目标从「证明 RH」改为「独立第二证明 + 理论框架 + 文献复核」。

### 情形 B：158 条里某一篇文献被误读（形式化正确，原文命题不同）

- 这是**最可能的失败模式**。25 万页、158 篇文献，人工无法逐篇核对。「5 年内人类消化」卡的就是这里。
- 关键性质：**这类错误不会触发 Lean 报错**，因为 Lean 只检查「命题 A 是否推出命题 B」，不检查「命题 A 是否为该论文的定理」。
- 若发生：RH 仍开放，QRH 完全有价值，且「找到那一篇」本身就是重大贡献。
- 结论：**继续**，且可以把「找出误读的那一篇」列为 QRH 的副线目标（成本低、上行空间大）。

### 情形 C：158 条里某一条实际是原文的猜想（被形式化成了定理）

- **最危险的情形**：外观是定理、实际是 conjecture，且能通过 Lean 核验。
- 这类错误与情形 B 同源，但性质更严重——它不是「读错」，是「把开放问题当已知」。
- 识别手段有限：只能靠对具体文献的领域知识，无法靠机器。
- 若发生：RH 仍开放。
- 结论：**继续**。这也是 QRH 与 Alpöge 最不重叠的地方——我们的二次矩路线不依赖任何一篇 automorphic 文献，天然免疫这一类错误。

### 情形 D：Lean 核验本身成立，但社区声明是转述

- 我们掌握的是报道（Lean/Mathlib 社区联合声明确认通过核验），**没有原件核验报告**。
- 本机无法复现编译（无 `git`、库未构建、`Main.olean` 不存在），因此「核验通过」这一环在本机是**不可验证的**。
- 这一条不影响 A/B/C 的分析，但必须在任何对外表述中标注清楚，不能把「报道说核验通过」写成「我们核验通过」。

### 决策矩阵

| | 情形 A（全对） | 情形 B（误读） | 情形 C（猜想冒充） |
|---|---|---|---|
| 继续 QRH（换靶子到 1/2 存在性） | 价值中（第二证明） | **价值高** | **价值高** |
| 继续 QRH（沿 α 参数化） | 价值低 | 价值低 | 价值低 |
| 暂停 QRH | 损失机会 | 损失机会 | 损失机会 |
| 转轨去做文献复核 | 价值高 | 价值高 | 价值高 |

**四种情形下，「暂停」都是劣选；「沿 α 参数化继续」也是劣选。唯一稳健的策略是「换靶子继续」。**

---

## 4. 建议的靶点定义

### 4.1 为什么换靶子

前一轮实验（`ProbeAlpha.lean`，已编译通过，`#print axioms` 仅 `[propext, Classical.choice, Quot.sound]`）已经证明：

- \(\alpha\) 在代数层是**标尺**，不是自由选择：\(\alpha \ge 1/2\) 的门槛卡在 `hxX` 需要的 \(x \le x^{2\alpha}\)；
- \(\alpha\) 接 \(\zeta\) 的可用窗口是 \([1/2,\,1)\)，因为 `ZetaLandauEps`（`StatementU.lean:24-27`）的 \(\theta\) 需满足 \(0 \le \theta < 1\)，\(\alpha = 1.2\) 接不上；
- 因此「\(\alpha\) 机制」这条线**已经见底**——继续挖只是在把同一件事换个写法重证一遍。

真正没有解决的，是 \(\alpha = 1/2\) 那一端**能不能构造出一个实例**。这才是靶点。

### 4.2 靶点：`SizeWindows` 的 \(1/2\) 实例

**命题（靶心）**：

存在一组具体参数
\[
(m,\; k,\; n,\; n_T,\; n_{T2},\; b,\; a_E),
\]
使 `SizeWindows` 的全部字段同时成立，从而

\[
G_z(x) \;\le\; x^{\,1/2+\varepsilon},
\qquad
G_z(x) = S_z(x) - x\log x + (1+\gamma)x,
\quad
S_z(x)=\sum_{n\le x}\Lambda(n)\left(\frac{x}{n}-1\right).
\]

一旦成立，经 `landau_zero_free_half_plane` + `riemann_hypothesis_of_power_bound`（`ChainSlopeWindows\RiemannHypothesisOfPowerBound.lean:9-36`，真证明）即得 \(\zeta\) 在 \(1/2<\Re s\) 无零点，进而由 `rh_of_every` 得 RH。

**为什么这是唯一独立靶点：**

| 属性 | 说明 |
|---|---|
| 独立于 Alpöge | 不经过任何一篇 automorphic 文献，只用二次矩的显式估计 |
| 独立于「α 机制」 | 不涉及 \(\alpha\) 参数化，直接构造 \(1/2\) 处的实例 |
| 可独立复核 | 一组具体参数 + 一组显式不等式，第三方可逐行验证，不需要理解 158 篇文献 |
| 若成立即新数学 | 与 Langlands 组装完全异源，正是丘成桐所说「绕过困难的不同方法」 |
| 天然免疫情形 C | 不依赖外部文献，不存在「猜想冒充定理」的缝 |

**为什么它难：** 它本质上是经典 RH 等价式之一。我们不假装它容易——但**难不等于没价值**，且它现在是我们唯一能自主推进的形态。

### 4.3 分层靶点（T0–T3）

按可达性分四层，先做低层，逐层上攻：

**T0（保底，1 周）——把「零实例」写成可检验的空实现清单**

- 逐条列出 `SizeWindows` 的每个字段，标出：哪些是「可由 \(x\) 显式计算」的真函数、哪些是 `_holds` 型常数；
- 产出一张表：字段 / 语义 / 是否可构造 / 卡在哪；
- 这一步不产出数学，但把「靶子到底缺哪几块砖」说清楚。此前 `GrowthInequalityDataExists` 的追踪就是这个方向的半成品。

**T1（可及，1 个月）——\(\alpha \in [1/2,\,1)\) 的完整显式参数表**

- 把 `ProbeAlpha` 的四个实例（\(\alpha=1/2,\ 6/5,\ 1,\ 3\) 中可用的三个）扩成一张连续表：每个 \(\alpha\) 对应的具体 \((m,k,n,n_T,n_{T2})\) 数值、误差项常数；
- 明确给出「\(\alpha\) 每下降 \(\delta\)，哪一项常数会爆」的定量关系；
- 产出物是一张表 + 一段说明：\(\alpha\) 的下降代价由哪个估计支付。这直接告诉我们 T2 的阻力在哪。

**T2（真正目标，不确定）——\(\alpha = 1/2\) 的存在性构造**

- 目标即 4.2 的靶心命题；
- 成败取决于 T1 表里「爆掉的常数」能否用更强的二次矩估计压回来；
- 若 T1 显示某一项在 \(\alpha \to 1/2\) 时发散且无补救，则 T2 在当前技术下不可达，需换估计技术（而非换参数）。

**T3（超出）——\(\alpha = 1/2\) 且误差项显式**

- 在 T2 基础上给出可计算的 \(\varepsilon\) 与常数；
- 若达成，这是比 Alpöge 更「人可读」的产物——一组可复核的显式不等式，而不是 25 万页。

### 4.4 副线（低成本、高上行）

**S1：158 条文献抽样复核**——从清单里挑 5–10 篇我们真正读得懂的（如 `partial_zeta_functional_equation`、`cheb_holds`、`linnik` 这类与我们二次矩路线相邻的），核对 Lean 命题与原文定理是否一致。不追求全查，只求找出第一个反例。

**S2：`MISSING` 36 条的澄清**——纯文本工作，补上 §2.4 的洞。成本低，且是任何对外表述的前提。

---

## 5. 判据与里程碑

### 5.1 「独立第二证明」的判据

一份证明要算「独立于 Alpöge」，须同时满足：

1. **不引用** `GlobalTheory.Published.*`、`CompanionTheory.Hypotheses₂.*`、`OpenLiteratureStatements` 中任何一项；
2. 输入端只有 `Mathlib` 与经典已知结果（如 PNT、显式零点自由区）；
3. 关键估计（二次矩、Lipschitz 权重、窗口）**可逐行复核**，不依赖「某某文献」；
4. 结论直达 \(\zeta\) 在半平面无零点，不经过 `EveryCharacter` / GRH-L。

**当前 `SizeWindows` 链满足 1、2、4，但 3 未满足（零实例）。** 填上 T2，四条齐。

### 5.2 里程碑

| 里程碑 | 内容 | 期限 | 判定 |
|---|---|---|---|
| M1 | T0 空实现清单 | 1 周 | 字段级「可构造/卡点」表 |
| M2 | T1 \(\alpha\) 显式表 | 1 个月 | 「\(\alpha\) 下降代价」定量关系 |
| M3 | T2 \(1/2\) 存在性 | 9 个月 | 至少一项非平凡下界收紧 |
| M4 | S1 文献抽样复核 | 3 个月 | 找到或排除第一个反例 |

### 5.3 停损判据

**若 M3 在 9 个月内对 \(1/2\) 处存在性没有任何结构性进展**（判据：无法证明任何一项估计在 \(\alpha \to 1/2\) 时不发散，或无法给出任何非平凡的常数收紧），则：

- QRH 降级为**理论框架研究**（A5/Ih 几何、常数机制），不再以「证明 RH」为立项目标；
- 资源转向 S1（文献复核）与 T3 之外的独立课题。

这条判据要写进项目立项书，避免无限期消耗。

---

## 6. 风险与未决项

### 6.1 已撤回的旧判断（必须记录，防止回流）

| 旧判断 | 出处 | 撤回理由 |
|---|---|---|
| 「`SizeWindowBrackets` 链在主链上」 | 早期 01 号报告 | 逐文件核实后确认不在主链，主链是文献组装 |
| 「`04:11` 那句『就是 RH 的解析等价形式本身』」 | `04_承重点结项.md:11` | 已被源码推翻（等价式是 `Zeta ↔ RiemannHypothesis := Iff.rfl`，不是主链断点） |
| 「3 字段撑不起 30+ 结果 ⇒ 假设拼接」 | 前一轮对话 | 158/196 是 `theorem`，`def : Prop` = 0 |
| 「检查器从未运行」 | 更早一轮 | 本机未构建 ≠ 原件未核验，已撤回 |

### 6.2 仍需补的洞

1. **§2.4 的 36 条 MISSING 未逐条定性**——14 条需回查原文，22 条属脚本缺陷；
2. **2 条正则误抓的真实目标未确认**；
3. **`Hypotheses₂` 成员的逐条类型分布未拉**——虽有 158 条 `theorem` 旁证，但 `Hypotheses₂` 命名空间本身是否混有 `structure` 字段引用，未系统核查；
4. **`landau_entire`（`Landau.lean:115-280`，中间 `:225-247`）未逐行读**，九个 `Link*` 供给未追；
5. **本机无法复现编译**——「核验通过」只能引述报道。

### 6.3 对外表述的口径纪律

- 不得写「我们核验了 Alpöge 的证明」——只能写「我们审计了其代码结构，文本层无未证占位」；
- 不得写「RH 已被证」——只能写「Alpöge 宣布已证，社区报道核验通过，数学界消化需时间」；
- 不得写「我们找到了 Alpöge 的漏洞」——除非 §6.2 第 1、2 项补完并给出具体反例。

---

## 附录：本文数据的复现命令

```
# 1) 全库 sorry/axiom 扫描
py -3.10 C:\proj2\_rh14_zeroside\scan_sorry.py

# 2) 196 条文献引理分类（本文第 2 节数据源）
py -3.10 C:\proj2\_rh14_zeroside\list_hyp2.py

# 3) 声明索引缓存（1,005,865 条 / 709,365 短名）
C:\proj2\_rh14_zeroside\_declidx.pkl

# 4) 依赖追踪（宽版 / 严版）
py -3.10 C:\proj2\_rh14_zeroside\trace_chain.py
py -3.10 C:\proj2\_rh14_zeroside\trace_chain2.py
```

**关键源文件（相对 `F:\F\BSD_GRH_RH\RH_14\lean\src`）**

| 文件 | 行 | 内容 |
|---|---|---|
| `Main.lean` | 4 | `theorem riemannHypothesis := rhOfAll` |
| `Supplements\Kernels\MainTheorems.lean` | 7 / 9 | `allChi` / `rhOfAll` |
| `...\CharacterBoxes\MainConclusion.lean` | 7 / 10 | `everyCharacter_of_row` / `everyCharacter` |
| `...\CharacterBoxes\EveryCharacter.lean` | 13-14 | `EveryCharacter`（GRH-L） |
| `...\IntegralStructures\RowSrc.lean` | 6 | `galoisLocalGlobalStrong_recParameter` |
| `...\ThirdPlaceSeries\EveryCharacterOfLiteratureOfVWin.lean` | 215-218 / 785-813 | `OpenLiteratureStatements` / 主包装 |
| `...\PublishedTheoremStatements\ProvedMore.lean` | 43-83 | `_holds` 改名转发 |
| `Formalism\StatementU.lean` | 24-27 | `ZetaLandauEps`（\(\theta \in [0,1)\)） |
| `Formalism\SizeWindowBrackets\ChainSlopeWindows\RiemannHypothesisOfPowerBound.lean` | 9-36 | `landau_zero_free_half_plane` / `riemann_hypothesis_of_power_bound` |
| `Formalism\SizeWindowBrackets\ChainSlopeWindows\LipschitzWeightAndMinimum.lean` | 507-592 | `proposition_size_bound`（`hxX` 为 \(\alpha\) 断点） |

---

**本文档状态**：待拍板。第 0、3、4、5 节的判断需用户确认后生效。
