# AMU-2026 Revision Stream R1: Afghan Catchment Area (Item 2), CSIRO Depth Comparison (Item 3) and the Ungauged Afghan Panj Bank (Item 4)

**Date:** 26 December 2026
**Scope:** External review Items 2, 3 and 4.
**Status:** Revision memo. Neither `reports/drafts/research_paper_draft.md` nor `reports/drafts/position_paper_draft.md` has been edited. The proposed wording below is for the single final integration pass. Nothing here means the work is ready for publication.
**Consistency:** Checked against `reports/revisions/R0_audit_legal_fao.md` and `reports/audit/audit_numbers_checked.csv`. GLDAS-2.0 is labelled with its actual coverage (1991–2014, and 2008–2014 where the 2008–2020 window is used). The proxy minimum is given as 0.2948. The GRDC budget range uses the audit's unrounded values, 27.8–37.1%. The cross-border transfer of the proxies is reported proxy by proxy, not as "within about 15%".

All modelled values are screening values: modelled runoff generation, not naturalised discharge. Areas quoted from the study are the study's Earth Engine geodesic areas. Areas computed in this revision are geodesic on WGS84 with pyproj. They differ from the study values by at most 0.03% (for example, 121,052.91 against 121,022.87 km²).

---

## 0. Inputs, scripts and one limitation

**Saved partial material used (not downloaded again):** `notes/r1/karim2024.pdf/.txt/.xml`, `notes/r1/karim_fig1.png`, `karim_fig2.png`, `karim_fig5.png`, `notes/r1/fao_afg_basins.geojson`. `notes/` is not committed.

**Scripts (run from the repository root with `/workspace/r1_nc_venv/bin/python`; full output in `logs/r1/r1_run_log.txt`):**

| Script | Purpose |
|---|---|
| `src/r1_boundaries.py` | Builds the candidate boundaries, computes geodesic areas and overlaps, and writes `data/processed/r1/boundary_areas.csv`, `boundary_overlaps.csv`, `components_by_fao_basin.csv`, `fao_panj_amu_parts.json` and `r1_boundaries.geojson` |
| `src/r1_terraclimate_fetch.py` | Gets TerraClimate v1.1 monthly runoff for 1991–2020 as OPeNDAP subsets from the public NKN THREDDS server. The cache is `/workspace/r1_rasters`, outside the repository |
| `src/r1_zonal.py` | Computes TerraClimate v1.1 zonal volumes with fractional cell coverage (20×20 sub-cells) and compares them with the study's Earth Engine TerraClimate checkpoints |
| `src/r1_boundary_rerun.py` | Raw volumes of the eight study products by boundary and period |
| `src/r1_corrected_decomposition.py` | Gauge-corrected volumes (variants A and B) by boundary and period, Karim-like domain shares, and the volume/depth decomposition |
| `src/r1_panj_bank.py` | Item 4: proxy dependence, alternative attribution methods, reach analysis and propagation to shares |
| `src/r1_maps.py` | Overlay maps in `figures/r1/` |

**Limitation.** Earth Engine could not be used. The stored credential is rejected with `invalid_grant`, and re-authorising needs the account holder. Pixel-level reruns on the study's own products were therefore possible only for boundaries that are unions or differences of regions already saved in the Earth Engine checkpoints. The FAO Panj-Amu polygon is not such a union. For it, the share of each saved component that falls inside the polygon was measured with a public copy of **TerraClimate v1.1**. That copy is a different version from the study's Earth Engine TerraClimate (IDAHO_EPSCOR, WorldClim/CRU TS4.0/JRA-55). Against the study checkpoints, its 1991–2020 means are 1.02–1.62 times as large, and the annual correlations are 0.56–0.82 (`tc_v11_vs_gee_tc_summary.csv`). It is therefore used **only for within-component fractions**, never for absolute volumes. GLDAS downloads from GES DISC redirect to Earthdata login, and ERA5-Land from CDS needs an API key. Neither was pursued.

---

## 1. Item 2: 121,023 km² (this study) against 92,041 km² (Karim et al., 2024)

### 1.1 What each figure covers

- **This study, 121,022.87 km²:** the HydroBASINS level-8 catchment above Kerki, intersected with Afghanistan (LSIB 2017), minus the Balkh/Khulm subtree (14,547.17 km²). Its components are:
  - the Afghan bank of the Panj above Nizhniy Pyandzh, including the Kokcha: 50,349.26 km²;
  - the Kunduz at Kulukh Tepa: 37,758.73 km²;
  - the remainder, "AFG rest": 32,914.88 km². This is the Amu-side Afghan lowland and plains west of the Kunduz, downstream of the Panj confluence.
- **Karim et al. (2024), Table 5:** "Panj-Amu 92,041 km²", 14.3% of the country. The text says the basin has "92,041 km² within Afghanistan … and 146,250 km² in neighbouring Tajikistan". The paper does not publish its basin polygon, and it does not say which boundary dataset defines the 92,041 km². **Their polygon could not be reproduced exactly.**
- **FAO/AIMS river-basin layer for Afghanistan** (`notes/r1/fao_afg_basins.geojson`): the Panj-Amu polygon covers 95,947.28 km² (geodesic). For comparison, the same layer gives Harirod-Murghab as 77,618.9 km², against 77,616 km² in Karim et al. The layer is close to, but not the same as, the Karim boundaries. It is used as the closest public Panj-Amu boundary, not as theirs.
- **Karim's Tajik figure of 146,250 km²** is larger than the whole of Tajikistan (about 143,100 km²) and larger than the Tajik part of the Amu basin above the Aral sink in our delineation (123,056 km², domain A). It cannot be matched to any Tajik unit in our delineation. It is reported here as printed and is not used.

### 1.2 Overlay results (`components_by_fao_basin.csv`, `fao_panj_amu_parts.json`, maps)

| Comparison | Area (km², geodesic) |
|---|---|
| This study, contributing Afghan area | 121,052.91 |
| Actively drained: Afghan bank of the Panj above Nizhniy Pyandzh + Kunduz | 88,131.04 (study value 88,107.99) |
| FAO Panj-Amu | 95,947.28 |
| FAO Panj-Amu inside this study's contributing area | 94,080.05 |
| This study's contributing area outside FAO Panj-Amu | 26,972.86, of which 26,839.56 is in the FAO **Northern** basin |
| AFG rest (32,922.00) inside FAO Northern | 26,782.68 |
| AFG rest inside FAO Panj-Amu | 6,096.97 |
| Actively drained inside FAO Panj-Amu | 87,983.10 (99.8%) |
| FAO Panj-Amu inside the Balkh/Khulm subtree | 1,698.01 |
| FAO Panj-Amu outside the Kerki Afghan part | 169.24 |
| In all three boundaries | 87,983.1 |
| In this study only (mostly FAO Northern) | 26,825.0 |

**Finding.** The 28,982 km² gap (121,023 − 92,041) is essentially the "AFG rest" component (32,915 km²). The FAO layer puts 81% of AFG rest in its **Northern** basin, not in Panj-Amu. The actively drained area (88,108 km²) plus the part of AFG rest that FAO puts in Panj-Amu (6,097 km²) gives 94,205 km². That is within 2.4% of Karim's 92,041 km² and within 1.8% of the FAO polygon (95,947 km²). Karim et al. (2024) place the Balkh, Sar-e Pul and Shirin Tagab rivers in their Northern basin (their Fig. 1). So the difference is one of **basin definition**: this study counts all Afghan land inside the Kerki catchment, including the Amu-side plains that the FAO classification assigns to the Northern basin. It is not a difference in the mapped extent of the Panj, Kokcha or Kunduz.

Maps:
- `figures/r1/r1_overlay_boundaries.png`: boundary outlines.
- `figures/r1/r1_overlay_difference_classes.png`: difference classes.
- `figures/r1/r1_panj_banks_reaches.png`: Panj banks and upstream gauge catchments.

### 1.3 Rerun on identical boundaries and periods

**Raw modelled generation, Afghan volume (km³/yr)** (`raw_volumes_by_boundary_period.csv`). The FAO column is approximate: it uses TerraClimate v1.1 within-component fractions.

| Product | Years actually covered (labelled 1991–2020) | Contributing 1991–2020 | Actively drained 1991–2020 | FAO Panj-Amu approx. 1991–2020 | Contributing, 2008–2020 window | Change, contributing |
|---|---|---|---|---|---|---|
| ERA5-Land | 1991–2020 | 25.511 | 23.519 | 23.524 | 23.811 | −6.7% |
| TerraClimate | 1991–2020 | 28.712 | 25.399 | 25.431 | 28.753 | +0.1% |
| FLDAS | 1991–2020 | 10.849 | 9.767 | 9.776 | 11.401 | +5.1% |
| GLDAS-2.0 | **1991–2014** | 21.105 | 18.774 | 18.804 | 19.624 (2008–2014) | −7.0% |
| GLDAS-2.1 | 2001–2020 | 17.452 | 14.998 | 15.033 | 19.638 | +12.5% |
| GLDAS-2.2 CLSM-DA | 2004–2020 | 2.122 | 1.809 | 1.813 | 2.021 | −4.8% |
| CHIRPS-MOD16 | 2001–2020 | 22.088 | 16.731 | 16.846 | 20.841 | −5.6% |
| CHIRPS-PML22 | 2001–2020 | 19.392 | 16.079 | 16.134 | 18.985 | −2.1% |

**Gauge-corrected generation (S1), ERA5-Land, GLDAS-2.0 and TerraClimate, variants A and B** (`corrected_volumes_by_boundary_period.csv`). The 1991–2020 values reproduce `reconciliation_screening.csv` to within 0.0003 km³.

| Boundary | 1991–2020 window (GLDAS-2.0: 1991–2014) | 2008–2020 window (GLDAS-2.0: 2008–2014) |
|---|---|---|
| This study, contributing (121,023 km²) | 19.62–22.31 km³/yr; depth 162.1–184.3 mm/yr; Kerki share 26.77–32.34% | 18.04–21.95 km³/yr; depth 149.0–181.4 mm/yr; share 26.86–32.15% |
| Actively drained (88,108 km²) | 17.29–20.31 km³/yr; depth 196.2–230.5 mm/yr | 16.11–18.87 km³/yr; depth 182.9–214.2 mm/yr |
| FAO Panj-Amu, approx. (95,947 km²) | 17.43–20.43 km³/yr; depth 181.7–212.9 mm/yr | 16.23–18.97 km³/yr; depth 169.2–197.8 mm/yr |

**Karim-like domain share** (Afghan part divided by the Panj above Nizhniy Pyandzh on both banks, plus the Kunduz):

| Afghan part used | 1991–2020 window | 2008–2020 window | Domain total, 1991–2020 window |
|---|---|---|---|
| Including AFG rest (the study's earlier approximation) | 51.93–58.12% | 51.54–58.06% | 36.89–42.08 km³/yr |
| Excluding AFG rest (actively drained) | 48.77–55.83% | 48.72–55.38% | 33.58–38.77 km³/yr |

Karim et al. give 16.0 of 42.7 BCM, or 37.5%.

**Findings for Item 2:**
1. Matching the boundary does not close the gap with Karim et al. On the actively drained boundary our Afghan volume is 17.29–20.31 km³/yr, against their 16.0. On the FAO boundary it is 17.43–20.43.
2. The domain share falls by only 2.3–3.2 percentage points when AFG rest is removed, from 51.9–58.1% to 48.8–55.8%. It stays well above 37.5%.
3. The larger part of the share gap is on the Tajik side. Karim et al. give 26.7 BCM for Tajikistan. Our corrected Tajik Panj above Nizhniy Pyandzh is 15.97–19.84 km³/yr.
4. The period matters for volumes but not for shares. In the 2008–2020 window the corrected contributing volume is 18.04–21.95 km³/yr, and the Kerki share stays at 26.86–32.15%.
5. The earlier statement in the research paper (Section 4.3) that our Afghan part is "3.6–6.3 km³/yr larger than theirs (16.0)" compares 19.62–22.30 on the contributing area. On the actively drained boundary the difference is 1.29–4.31 km³/yr.

---

## 2. Item 3: CSIRO 173.8 mm/yr against this study's 162.1–184.3 mm/yr

"CSIRO" here is Karim et al. (2024), whose authors are at CSIRO. Their Table 5 gives a spatially averaged water yield of 173.8 mm for Panj-Amu. That equals 16.0 BCM / 92,041 km² = 173.84 mm. This study's 162.1–184.3 mm/yr is the corrected contributing volume, 19.62–22.31 km³/yr, divided by 121,022.87 km².

**Identity:** V = A × d. The symmetric (Bennet) split is:
- area effect = (A − A_K) × (d + d_K) / 2
- depth effect = (d − d_K) × (A + A_K) / 2

Source: `karim_volume_depth_decomposition.csv`.

| This study's boundary and period | Volume (km³/yr) | Depth (mm/yr) | Volume difference from 16.0 | Area effect (km³) | Depth effect (km³) |
|---|---|---|---|---|---|
| Contributing, 1991–2020 window | 19.62–22.31 | 162.1–184.3 | +3.62 to +6.31 | +4.87 to +5.19 | −1.24 to +1.12 |
| Contributing, 2008–2020 window | 18.04–21.95 | 149.0–181.4 | +2.04 to +5.95 | +4.68 to +5.15 | −2.64 to +0.81 |
| Actively drained, 1991–2020 window | 17.29–20.31 | 196.2–230.5 | +1.29 to +4.31 | −0.80 to −0.73 | +2.02 to +5.11 |
| Actively drained, 2008–2020 window | 16.11–18.87 | 182.9–214.2 | +0.11 to +2.87 | −0.76 to −0.70 | +0.82 to +3.63 |
| FAO Panj-Amu approx., 1991–2020 window | 17.43–20.43 | 181.7–212.9 | +1.43 to +4.43 | +0.69 to +0.76 | +0.74 to +3.67 |
| FAO Panj-Amu approx., 2008–2020 window | 16.23–18.97 | 169.2–197.8 | +0.23 to +2.97 | +0.67 to +0.73 | −0.43 to +2.25 |

**Findings for Item 3:**
- On this study's own boundary, the depths are close: the ratio to 173.8 mm is 0.93–1.06. The volume is 23–39% larger, and that difference comes mainly from the area, which is 31.5% larger. AFG rest has a low yield. Its raw depth is 60.5 mm/yr in ERA5-Land, against 210.8 mm/yr for the whole contributing area.
- The similar depths therefore hide a real difference in yield. Compared on the actively drained or FAO boundary, our corrected depth is higher than 173.8 mm in the 1991–2020 window: 196.2–230.5 mm and 181.7–212.9 mm. In the 2008–2020 window it is 182.9–214.2 mm and 169.2–197.8 mm.
- So the agreement in depth is partly a coincidence of a larger, drier area. The papers should not present the similar depths as agreement between the two studies.
- The comparison also mixes definitions. Karim et al. model water yield for 2008–2020 with a calibrated rainfall–runoff model. Our figures are gauge-corrected gridded generation.

---

## 3. Item 4: the ungauged Afghan bank of the Panj outside the Kokcha

Base quantity: observed Panj at Nizhniy Pyandzh minus observed Kokcha at Khojaghar, over the five common complete years (1965, 1966, 1967, 1971, 1978). The mean is 26.8282 km³/yr, as in the study.

### 3.1 How much the result depends on the proxies

- **Study method (M1):** the Afghan share of the difference ranges from 0.2948 to 0.5141 across the 12 proxies, with a median of 0.3610. That is 7.91–13.79 km³/yr, median 9.69.
- **Leave-one-out:** the range stays 0.2948–0.5141 unless CHIRPS-PML22 is left out. Without it, the maximum falls to 0.4441 (`panj_bank_leave_one_out.csv`). The upper end therefore depends on one proxy. The lower end does not depend on any single proxy.
- **Cross-border transfer:** the ratio of observed to proxy values at the Afghan Kokcha (Khojaghar) divided by the same ratio at the Tajik Gunt (Khorog) ranges from 0.579 (TerraClimate runoff) to 1.864 (MOD10A1 snow-cover area). This matches the audit finding (`RP4.2-transfer`) that the proxies do not transfer across the border "within about 15%".

### 3.2 Alternative attribution methods (`panj_bank_method_summary.csv`, `panj_bank_methods_by_proxy.csv`)

| Method | Afghan share of the difference | Volume (km³/yr) |
|---|---|---|
| M1 proxy share (study) | 0.2948–0.5141, median 0.3610 | 7.91–13.79 |
| M2 area share: 29,419.25 / 95,663.26 km² | 0.3075 | 8.25 |
| M3 bank-specific bias correction: Afghan-bank proxy × obs/proxy at Kokcha Khojaghar; Tajik-bank proxy × obs/proxy at Gunt Khorog | 0.2063–0.4958, median 0.3830 | 5.53–13.30 |
| M3b as M3, with the median of three Afghan gauges (Khojaghar, Jurm, Baharak) | 0.2063–0.4871, median 0.3615 | 5.53–13.07 |
| M4 Kokcha specific-yield transfer: 6.2325 km³ / 20,930.01 km² = 297.78 mm × 29,419.25 km² | 0.3265 | 8.76 |
| M5 reach-resolved proxy split (Section 3.3) | 0.2958–0.4424, median 0.3647 | 7.94–11.87 |
| M6 equal split (reference only) | 0.5000 | 13.41 |

The lowest value, 0.2063, comes from TerraClimate runoff under M3 and M3b. TerraClimate's observed-to-proxy ratio is 0.84 at the Kokcha and 1.45 at the Gunt.

### 3.3 Upstream-reach check (`panj_reach_increments_observed.csv`, `panj_reach_proxy_shares.csv`)

Observed increments on each reach's own common years (not concurrent across reaches):

| Reach | Common years (n) | Increment (km³/yr) |
|---|---|---|
| Above Ishkashim | 1978–1985 (8) | 3.921 |
| Ishkashim to Shidz | 1978–1985 (8) | 11.760 |
| Shidz to Khirmandzho | 1971–1985 (8) | 10.289 |
| Khirmandzho to Nizhniy Pyandzh, minus the Kokcha | 1967, 1971, 1978 (3) | 0.405 (annual values from −2.729 to 3.024) |

- The four terms sum to 26.375 km³/yr, against the study's difference of 26.828. They were scaled by 1.0172.
- Almost all of the Panj difference is generated above Khirmandzho. The net increment between Khirmandzho and Nizhniy Pyandzh, outside the Kokcha, is about 0.4 km³/yr, and it is negative in some years. That points to transmission losses or gauge uncertainty, but this cannot be separated with the available records.
- The proxy Afghan share differs sharply by reach:
  - above Ishkashim (Wakhan): 0.649–0.779;
  - Ishkashim to Shidz: 0.032–0.161, because the large right-bank tributaries (Gunt, Bartang and others) join there;
  - Shidz to Khirmandzho: 0.380–0.628.
- Splitting each reach by its own proxy share (M5) gives 0.2958–0.4424. The median, 0.3647, is close to the study median of 0.3610. The reach check narrows the upper end but supports the central value.

### 3.4 Propagation to the Afghan share (`panj_bank_share_propagation_summary.csv`)

For the Kerki generation estimates, each S1 estimate's own corrected non-Kokcha Panj (Afghan plus Tajik bank) is split by the method's share, and the estimate's corrected total is kept fixed.

| Method | Kerki generation, S1, six estimates | Observed budget 1965–1977 (Appendix A5(d)) |
|---|---|---|
| Study S1 as published | 26.77–32.34% | — |
| M1 proxy envelope applied to every estimate | 26.77–37.37% | 27.81–37.09% (audit: 27.8–37.1%) |
| M2 area share | 27.22–29.61% | 28.35% |
| M3 bias-corrected | 23.66–36.69% | 24.07–36.31% |
| M3b bias-corrected, median Afghan gauge | 23.66–36.36% | 24.07–35.95% |
| M4 Kokcha specific yield | 27.89–30.33% | 29.16% |
| M5 reach-resolved | 26.81–34.68% | 27.86–34.06% |
| M6 equal split | 33.98–36.84% | 36.49% |

**Findings for Item 4:**
- The published S1 range of 26.77–32.34% uses each product's own bank split. It does not apply the full 12-proxy envelope (0.2948–0.5141) to every estimate. If that envelope is applied to every estimate, the upper end becomes 37.37%. The papers should say which spread the S1 range represents.
- Across the alternative methods, the central values cluster at 0.31–0.38. These are the area share (0.3075), the Kokcha yield transfer (0.3265), the proxy median (0.3610), the reach-resolved median (0.3647) and the bias-corrected median (0.3830).
- The full envelope, including bank-specific bias correction, is 0.206–0.514. The corresponding Kerki share is about 23.7–37.4%.
- No method uses a gauge on the Afghan bank outside the Kokcha, because none exists in the records used. All methods remain indirect.

---

## 4. Proposed paper wording (British English, for the integration pass)

**Research paper, Section 4.3 (Karim comparison). Replace the sentences beginning "The one substantive difference is with Karim et al. (2024)…" with:**

> The one substantive difference is with Karim et al. (2024), the only other calibrated model. They report 92,041 km² for the Panj-Amu basin within Afghanistan, against 121,023 km² for the Afghan contributing area used here. They do not publish their basin polygon. The overlay shows that the 28,982 km² difference is almost entirely the 32,915 km² of Afghan land inside the Kerki catchment west of the Kunduz and downstream of the Panj confluence. The FAO basin classification places 81% of that land in its Northern basin rather than in Panj-Amu. The Afghan bank of the Panj above Nizhniy Pyandzh plus the Kunduz covers 88,108 km², and 99.8% of it lies inside the FAO Panj-Amu polygon (95,947 km²). On that actively drained boundary our corrected Afghan volume is 17.29–20.31 km³/yr, 1.29–4.31 km³/yr above their 16.0. Our share of the Panj–Amu domain is 48.8–55.8%, against 51.9–58.1% when the western Afghan area is included, and against their 37.5%. Matching the boundary and the period (2008–2020: 48.7–55.4%) therefore does not close the gap. The larger part of the difference lies on the Tajik side, where they report 26.7 BCM and our corrected Tajik Panj is 15.97–19.84 km³/yr. Their Tajik area of 146,250 km² exceeds the area of Tajikistan and could not be matched to our delineation.

**Research paper, new sentences on depth (Section 4.3 or the comparison table):**

> Karim et al. (2024) give a mean water yield of 173.8 mm/yr for the Afghan Panj-Amu basin (16.0 BCM over 92,041 km²). Our corrected generation over the larger contributing area is 162.1–184.3 mm/yr. The similar depths do not mean the two estimates agree. Our area is 31.5% larger, and the additional land has a low yield. Split symmetrically, the 3.62–6.31 km³/yr volume difference consists of an area effect of +4.87 to +5.19 km³/yr and a depth effect of −1.24 to +1.12 km³/yr. On the actively drained boundary our corrected depth is 196.2–230.5 mm/yr (182.9–214.2 mm/yr for 2008–2020).

**Research paper, Section 4.2 (Panj bank). Replace "The proxies transfer across the border within about 15% at single-country gauges." with:**

> Transfer of the proxies across the border was checked at single-country gauges. The ratio of observed to proxy values at the Afghan Kokcha, divided by the same ratio at the Tajik Gunt, ranges from 0.58 to 1.86 across the twelve proxies, so transfer is not uniform. Alternative attributions give Afghan shares of the observed Panj difference of 0.31 (area share), 0.33 (transfer of the Kokcha specific yield), 0.30–0.44 (reach-resolved proxy split) and 0.21–0.50 (bank-specific bias correction), compared with 0.29–0.51 for the uncorrected proxies. Observed increments show that almost all of the Panj difference is generated above Khirmandzho. The net increment between Khirmandzho and Nizhniy Pyandzh outside the Kokcha is about 0.4 km³/yr over three common years.

**Research paper, Section 4.2 or the limitations.** Add:

> The range 26.77–32.34% uses each corrected product's own split of the Panj banks. Applying the full twelve-proxy range (0.2948–0.5141) to every corrected estimate gives 26.77–37.37%.

**Position paper.** No change is proposed beyond a possible clause, if the comparison with Karim et al. is mentioned:

> The difference from the calibrated CSIRO assessment (Karim et al., 2024) is largely one of basin definition and of the volume attributed to the Tajik side; on comparable Afghan boundaries our estimate remains above theirs.

This clause should be checked against the diplomatic register (standard 13) before use.

---

## 5. Unresolved

1. Karim et al. (2024) do not publish their basin polygon, so the identical-boundary rerun uses the actively drained boundary and the FAO Panj-Amu polygon as proxies. Their Tajik area of 146,250 km² remains unexplained.
2. Earth Engine authentication failed (`invalid_grant`). The FAO-boundary volumes for the study products are approximations based on TerraClimate v1.1 fractions. A pixel-level rerun on ERA5-Land, GLDAS-2.0 and the study's TerraClimate needs renewed Earth Engine access.
3. The upstream-reach increments use non-concurrent years, and the Khirmandzho to Nizhniy Pyandzh reach has only three common years.
4. `data/processed/r1/r1_boundaries.geojson` contains geometry derived from the saved FAO layer. It is left uncommitted with `notes/` until the layer's licence is confirmed. It can be regenerated with `src/r1_boundaries.py`.
