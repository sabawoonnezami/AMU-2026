# Published estimates of Afghanistan's share of Amu Darya flow: dossier and comparison

Prepared 7 December 2026 (Europe/London). Research only: neither paper has been edited. Companion files: `data/processed/published_estimates.csv` (one row per estimate, with the six criteria), `src/published_estimates_decomposition.py`, `data/processed/published_estimates_decomposition.csv` and `logs/published_estimates_decomposition_run_log.md`. Downloaded source documents are kept in `data/raw/published_estimates/` and `data/raw/addon_docs/`, which are git-ignored and are not redistributed.

Conventions: "printed" means the figure appears in the source; "derived" means we divided two printed numbers; "not stated" means the source does not say. Quotations keep their original spelling.

## 1. Summary

| # | Source | Afghan figure | Measures | Method | Period | Gauge-checked | Uncertainty | Reproducible | Panj split |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Sokolov (2000), SIC ICWC | 11.593 of 79.280 km³ (14.5%), "Afghanistan and Iran" | natural flow formed, Greater Amu basin | not stated | not stated | not stated | none | no | given (Afghan 3.200 of 34.289 = 9.33%), basis not stated |
| 2 | Dukhovny & Sokolov (2003), UNESCO PCCP | 14.50 of 79.280 km³ (18.29%, derived); 9.5–13.4 km³ "connected with principal rivers" | natural flow by state | not stated | not stated | not stated | range of "different assessments" | no | not stated |
| 3 | Dukhovny & Sokolov (2002), cited by Dukhovny (2008) | 11.6–13.5 km³ | flow formed in Amu-connected catchments | not stated | not stated | not stated | range | no | not stated |
| 4 | Main Water Strategy Provisions (1996), via Rakhimov & Kamolidinov (2014) | 6.18 of 78.46 km³ (7.88%) | water entering the Amu by country | not stated | not stated | not stated | none | no | not stated; arithmetic consistent with the whole Panj credited to Tajikistan |
| 5 | FAO AQUASTAT (2012) | 11.70 of 78.46 km³ (14.91%; "15 percent") | internal renewable surface water | country sum; source of 11.70 not stated | not stated | not stated | none | no | not stated |
| 6 | CAWater-Info table1 (undated) | 10.814 of 74.22 km³ (14.6%), "Afghanistan and Iran" | natural flow, Zeravshan excluded | not stated | not stated | not stated | none | no | given (Afghan 3.300 of 33.381), basis not stated |
| 7 | Ahmad & Wasiq (2004), World Bank | ~12 bcm (Amu-reaching rivers) to ~17 bcm (all northern rivers) of ~75; 16.0–22.7% derived | flows by river set | compilation of three Soviet-era studies; Badakhshan from a basin-average runoff rate | 1960s–1970s | partly (Kunduz, Kokcha) | range 13.3–19 km³ | no | stated by study: Afghan Panj bank 0–4.56 km³, called "grossly under estimated" |
| 8 | Nathan Associates & Louis Berger (1992), USAID | "approximately 25 to 30 percent" | share of total runoff | not stated | not stated | not stated | range only | no | not stated |
| 9 | Klemm & Shobair (2010), FAO/MEW | 22 of 80 km³ (27.5%) | generated flow by country | "Author's estimates adopted from various sources including MEW" | not stated | not stated | none | no | not stated |
| 10 | Government of Afghanistan (policy annex, c. 2008) | 24 of 80.2 km³ (30%) | contribution by state | not stated | not stated | not stated | none | no | not stated |
| 11 | Vinokurov et al. (2023), EDB | adopts 27.5%; reports 30% and "13.5 to 24.6 km³" | compilation | none of its own | – | – | range of others | no | not stated |
| 12 | UNEP, GRID-Arendal & Zoi (2011), ENVSEC | "6 to 17 km³" | water formation in Afghanistan's section | compilation | not stated | not stated | range of sources | no | not stated |
| 13 | Rycroft & Wegerich (2009) table | ICWC 8.06 km³ ("Afghanistan and Iran"); SPECA (2001) 21.6 km³ | flow by state | not stated | not stated | not stated | none | no | not stated |
| 14 | Soviet design-institute estimates listed by SIC ICWC | 9.0–19.6 km³ (Antonov 1994: Panj resources formed in Afghanistan 16 km³) | flow formed in North Afghanistan | not stated | 1968–1994 publications | not stated | spread across studies | no | Antonov gives an Afghan Panj volume |
| 15 | Karim et al. (2024) | 16.0 of 42.7 BCM (37.47%, derived) | calibrated water yield, Panj–Amu domain only | GR4J/GR4JSG, eWater Source | 2008–2020, daily | yes, one headwater gauge in the Panj–Amu basin | none stated | data on request at publication; no code | by territory |
| 16 | Faizee, Faqiryar, Mohamed & Sehring (2026) | cites 13–15% (SIC ICWC) and 30% (government) | secondary | none of its own | – | – | – | – | cites 42% of the Panj catchment in Afghanistan |
| 17 | **This study** | **19.62–22.31 of 68.98–78.73 km³ (26.77–32.34%)** | corrected generation above Kerki | 8 gridded products, 3 gauge-corrected; 12 proxies for the ungauged bank | 1991–2020; gauges 1936–1985 | yes (annual ratios; GRDC 1965–1977 gives 28.0–36.9%) except the Afghan Panj bank outside the Kokcha | spread across 3 products × 2 variants | yes (code, data, logs; public on deposit) | stated: 0.30–0.51 of the observed Panj difference |

## 2. Source-by-source notes, with quotations

### 2.1 Sokolov (2000), SIC ICWC: the source of the 13–15% cluster
- **Where read.** CAWater-Info, "Water resources of Amu Darya River basin", English and Russian pages (opened 7 December 2026). The table is headed "Natural surface flow in the Amudarya River basin (mean annual runoff, km3/year)" and cites "Sokolov V.I. Delineation of the boundaries of transboundary, local, and mixed-type surface water catchments in the Aral Sea basin and their quantitative assessment // … Collected papers of SIC ICWC, Issue 2, 2000". We searched for the 2000 paper on CAWater-Info and the web and did not find it online; the method is therefore **not stated** in anything we could read.
- **Table as printed** (km³/yr; Kyrgyzstan / Tajikistan / Uzbekistan / Turkmenistan / Afghanistan and Iran / total): Pyandj –/31.089/–/–/3.200/34.289; Vakhsh 1.604/18.400/–/–/–/20.004; Kafirnigan –/5.452/–/–/–/5.452; Surkhandarya –/0.320/3.004/–/–/3.324; Kashkadarya –/–/1.232/–/–/1.232; Zeravshan –/4.637/0.500/–/–/5.137; Murgab –/–/–/0.868/0.868/1.736; Tedjen –/–/–/0.560/0.561/1.121; Atrek –/–/–/0.121/0.121/0.242; Rivers of Afghanistan –/–/–/–/6.743/6.743; Total 1.604/59.898/4.736/1.549/11.593/79.280; % 2.0/75.6/6.0/1.9/14.5/100.
- **The text on the same page** reads: "About 14.6 % of Amudarya water is formed on the Afghan territory and in Iran", and "The total mean annual flow of all rivers in the Amudarya river basin (without the Zeravshan) estimated about 74.14 km3".
- **The Russian page** adds a sentence absent from the English page: "Различают Большой бассейн Амударьи, который включает реки, впадающие в Амударью, но в настоящее время утратившие с ней гидрологическую связь: бассейны Зеравшана, Кашкадарьи, Мургаба, Теджена (Герируд), Атрека, а также рек северного Афганистана — Балх, Хульм, Сарыпуль и Кайсар." (The Greater Amu Darya basin includes rivers that have lost their hydrological connection with the Amu: the Zeravshan, Kashkadarya, Murgab, Tedjen (Harirud), Atrek and the rivers of northern Afghanistan.)
- **Institution and funding.** The table is from a 2000 SIC ICWC publication. CAWater-Info, which republishes it, was built under the CAREWIB project, which "is funded by SDC and implemented by SIC ICWC in Tashkent with the assistance of the UNECE and UNEP/GRID-Arendal office in Geneva. The Project Phase-1 started on 1 December 2003" (CAREWIB Q2 2011 report, PDF p. 3; the "About" page names UNECE and Zoi Environment Network). **The 2000 study predates CAREWIB, and we found no evidence that SDC funded it.** The accurate wording is that the figure is *hosted on* an SDC-funded portal, not that it was *produced* with Swiss funding.

### 2.2 Verification of the Sokolov table (task 3)
1. **Does the 14.5% include Iran?** Yes. The column is headed "Afghanistan and Iran" (Russian "Афганистан и Иран"). Iran's part is not stated. The Atrek entry (0.121) can only be Iranian, because Afghanistan has no Atrek catchment; the Tedjen entry (0.561) is shared by Afghanistan and Iran. So Iran's part is 0.121–0.682 km³ on the table's own rows (assumption A2). Dukhovny & Sokolov (2003, Table 2, p. 3) list Iran at 0.86 km³ against the same 79.280 total.
2. **Does it include rivers that do not reach the Amu?** Yes. The Murgab, Tedjen and Atrek never reach the Amu (the Atrek drains to the Caspian); the Zeravshan and Kashkadarya no longer do. SIC ICWC's own Russian page and Dukhovny & Sokolov (2003, p. 3) say so. "Rivers of Afghanistan" (6.743) does not list its contents; since the northern blind rivers have no other row, they are probably inside it (assumption A3).
3. **Arithmetic.** The "Afghanistan and Iran" rows sum to **11.493**, not the printed 11.593. All other columns and all row totals close exactly, and the grand total 79.280 closes only with 11.493. The printed 14.5% equals 11.493/79.280 (14.50%); 11.593/79.280 would be 14.62%. We treat 11.593 as a typographical slip (A1). The same pattern appears in the undated CAWater-Info table1 (rows sum to 10.864 against a printed 10.814).
4. **Afghanistan's share of Amu-reaching flow only** (`published_estimates_decomposition.csv`, block B):

| Step | Definition | Afghan km³ | Total km³ | Share |
|---|---|---|---|---|
| A0 | As printed | 11.593 | 79.280 | 14.62% (printed 14.5%) |
| A1 | Column recomputed | 11.493 | 79.280 | 14.50% |
| B3 | Drop Murgab, Tedjen, Atrek (removes all Iranian flow) | 9.943 | 76.181 | 13.05% |
| B4 | Also drop Zeravshan, Kashkadarya | 9.943 | 69.812 | 14.24% |
| B5 | Also drop Afghan blind rivers (2.048–2.152, Ahmad & Wasiq 2004, Table 6) | 7.791–7.895 | 67.660–67.764 | 11.51–11.65% |

   On an Amu-reaching basis the Sokolov table gives Afghanistan **11.5–14.2%**. Removing the non-Amu rivers does not raise the Afghan share; it lowers it slightly, because those rivers were also counted on the Afghan side.
5. **Consistency with gauges** (block C). Afghanistan's two gauged Amu tributaries carried 9.46–9.62 km³/yr (Kokcha at Khojaghar 6.11–6.25; Kunduz at Kulukh Tepa 3.35–3.37; 1964–1978, already depleted by Afghan use). Sokolov's Afghan Amu-reaching volume (9.943) leaves **0.32–0.48 km³/yr** for the whole ungauged Afghan bank of the Panj (29,419 km² outside the Kokcha). If "Rivers of Afghanistan" contains the blind rivers, the table's Afghan total is **1.57–1.83 km³/yr below the gauged Kokcha and Kunduz alone**. Sokolov credits Afghanistan with 3.200 km³ for the entire Panj, about half the gauged flow of the Kokcha alone. The alternative reading, with the Kokcha inside "Rivers of Afghanistan", would leave 0.49–0.63 km³ for the Kunduz and the blind rivers together, whereas the Kunduz alone delivers 3.35 km³ at its mouth. That reading is therefore inconsistent with the gauges.
6. **Changing only the Panj split** (block D; assumption A5: every other number in the table is held fixed; the Afghan part of the 34.289 km³ Panj becomes the observed Kokcha, 6.11, plus f × the remainder, with f = 0.30/0.36/0.51 from the paper's proxies):

| Basis | Sokolov split | Kokcha only (gauge minimum) | This study's split, f = 0.30 / 0.36 / 0.51 |
|---|---|---|---|
| B3 (non-Amu rows dropped) | 13.05% | 16.87% | 27.97% / 30.19% / 35.74% |
| B4 (Amu-reaching rows) | 14.24% | 18.41% | 30.52% / 32.94% / 39.00% |
| B5 (Amu-reaching, blind rivers removed) | 11.51% | 15.82% | **28.31% / 30.81% / 37.06%** |

   With nothing else changed, the Panj split alone moves the Afghan share on the cleanest basis (B5) from 11.51% to 28.31–37.06%, a rise of **16.8–25.6 percentage points (19.3 at the median proxy)**. Of that rise, 4.3 points come from crediting the gauged Kokcha to Afghanistan and the rest from the ungauged Afghan bank. The resulting range overlaps this study's 26.77–32.34% and lies within the GRDC check range of 28.0–36.9%. The other steps (Iran, non-Amu rivers, blind rivers, arithmetic) together move the figure by less than 3 points.
7. **Earlier and later versions of the same table** (block E). Dukhovny & Sokolov (2003) keep the 79.280 total but give Afghanistan alone 14.50 km³ and Iran 0.86. Relative to the 2000 table, 3.867 km³ moves to Afghanistan and Iran together. Tajikistan loses 4.168 km³, of which 0.320 is the Surkhandarya entry moving to Uzbekistan, leaving 3.848 km³ moved to the Afghan side. That is numerically consistent with a revised Panj split, but the 2003 text does not give a reason. The 1996 Main Provisions table (via Rakhimov & Kamolidinov, 2014, Table 2, p. 162) gives Afghanistan 6.18 of 78.46 km³ (7.88%). Its river table (Table 1, p. 161) lists the Panj (33.4 km³) without a country split, Kunduz 3.48 and "Rivers of North Afghanistan" 2.01. Its arithmetic is consistent with the whole Panj, Kokcha included, being credited to Tajikistan (inference A6).
8. **What we cannot establish.** How Sokolov derived the 3.200 km³, which rivers sit inside 6.743, the reference period, and whether the figures are natural or observed flow. A respectful request to SIC ICWC for the 2000 paper would settle this.

### 2.3 Other SIC ICWC material
- **Dukhovny (2008)**, *Water resources of Afghanistan* (SIC ICWC/CAREWIB), foreword, p. 6, by the SIC ICWC director: "Доклад Правительства дает вклад в Амударью и притоки в размере 24 км3 в год, (30 % от стока Амударьи). Такой подсчет не правомочен, ибо нужно брать только площадь водосборов рек, связанных с Амударьей." (The Government's report gives 24 km³/yr (30%); such a calculation is not valid, since only the catchments of rivers connected with the Amu should be counted.) He continues: "По данным В. Духовного и В. Соколова, объем воды, непосредственно формируемый на территории бассейна р. Амударья, составляет от 11,6 до 13,5 км3." (According to Dukhovny and Sokolov, the volume formed directly within the Amu Darya basin is 11.6 to 13.5 km³), citing a 2002 SIC ICWC report that we did not find online. **The same Amu-connected criterion excludes the Murgab, Tedjen, Atrek and blind-river entries that the Sokolov (2000) table counts.**
- **SIC ICWC "Water resources of Afghanistan" page** (CAWater-Info, Afghanistan section): "there are many papers and publications that unfortunately sometimes make a mess of the real situation with the role of Afghanistan in the feed of the Amudarya river basin." It lists Bostanzhoglo, Leontyev & Ismayilov (Soyuzgiprovodkhoz, 1992), 19.6 km³; Pyatigorskiy (1969), "including Harirut 10-11 km3"; V.I. Antonov (Vodproyekt, 1994), "the volume of Pyanj water resources forming within Afghanistan 16 km3"; Shults (1968), "370 m3/sec or 11544 million m3 on page 28 and 290 m3/sec or 9.048 million m3 on page 30"; and Kiyatkin (Giprovodkhoz, 1984), 18.07 km³.
- **Dukhovny & Sokolov (2003)**, p. 34: "Afghanistan, which different assessment indicate is the source of from 9.5 up to 13.4 km3 of water resources connected with principal rivers".

### 2.4 FAO AQUASTAT (2012)
p. 5: "About 11.7 km3 (not including 1.9 km3 of the northern basin, which mainly evaporates before reaching the Amu Darya) or 15 percent of Amu Darya water is formed in Afghanistan." Also p. 5: "This is calculated by adding the long-term average annual internal renewable surface water resources (IRSWR) of the basin in the different countries: Kyrgyzstan 1.93 km3, Tajikistan 59.45 km3, Uzbekistan 4.70 km3, Afghanistan 11.70 km3 and Turkmenistan 0.68 km3." Table 3 (p. 6) puts the Tedzhen–Murghab basin in a separate column (Afghanistan 3.1 km³) and marks Tajikistan's 59.45 as "Includes 3.09 km3 of Zeravshan river". No source is given for 11.70 and the Panj split is not stated. FAO uses the same 78.46 km³ total as the 1996 Main Provisions (6.18 for Afghanistan), but redistributes it: Afghanistan +5.52, Tajikistan −3.45, Turkmenistan −2.10, Kyrgyzstan +0.03. FAO does not explain the change. If 11.70 includes the gauged Kokcha and Kunduz (A4), 2.08–2.24 km³ remains for the ungauged Afghan Panj bank. Without the Zeravshan in the total the share is 15.52%.

### 2.5 Ahmad & Wasiq (2004), World Bank
- p. 3: "rivers with permanent flow to the Amu Darya have 12.2 bcm".
- Table 6, p. 11 (source: "ICWC, Tashkent, Uzbekistan, Assessment of Water Resourced in Northern Afghanistan, page 13"), rivers flowing into the Amu (million m³):
  - Shultz: 11,639.4 (Kunduz 3,619; Kokcha 5,397; Badakhshan rivers 2,623.4, "Estimated based on a runoff rate of 2.73 l/s/km, using average runoff rate of the basin").
  - Master Plan 1967: 14,102 (Badakhshan 4,555).
  - Pyatigorsky 1978: 9,307, with the Badakhshan rivers listed as "(blind)".
- p. 14: "flows from these rivers have never been measured … the estimated arbitrary flows are grossly under estimated", and "Annual flow of these rivers is about 12 bcm", against "about 17 bcm" for all northern rivers.

This is the clearest published statement that the low figures rest on unmeasured, rate-based values for Afghanistan's bank of the Panj. It is consistent with the bookkeeping explanation, but it is the World Bank authors' judgement, not proof of how SIC ICWC built its table.

### 2.6 Nathan Associates & Louis Berger International (1992), for USAID
Read through the Scite full-text index; the USAID PDF (PNABL957) refused download, so no page number is available. The quotation is: "Although most of the Amu Darya's flow originates in drainages in the former Soviet Union, a significant amount of the total runoff—approximately 25 to 30 percent—is contributed by the Afghanistan portion of the basin." The report gives no calculation or source for this figure.

### 2.7 Klemm & Shobair (2010)
p. 4: Afghanistan "22,000*" million m³, 27.5% of 80,000. The footnote reads "the amount of 22,000 million m3 shows the amount of water generated in Afghanistan, out of which an estimated amount of 5,000 million m3 is used inside Afghanistan", with the source given as "Author"s estimates adopted from various sources including MEW of Afghanistan." Vinokurov et al. (2023, Table 22, p. 84) reproduce it.

### 2.8 Government of Afghanistan, about 24 km³ (30%)
The earliest form we found is a table in the Russian translation of an Afghan transboundary water policy annex, printed in Dukhovny (2008), p. 13. It gives Afghanistan 24* km³/yr (30%), Tajikistan 49.0 (61%), Uzbekistan 4.8 (6%), Turkmenistan 0.82 (1%) and Kyrgyzstan 1.6 (2%), with the note "цифры по Афганистану различны" (figures for Afghanistan vary). No method is given. Vinokurov et al. (2023), p. 83: "according to the government of Afghanistan, the water resources of the Amu Darya River are 80.2 km3, of which 24 km3 (30%) are formed in Afghanistan and 49 km3 (61%) in Tajikistan." Faizee et al. (2026), p. 8, cite this as "(Vinokurov et al., 2023)", but no Vinokurov entry appears in their reference list.

### 2.9 UNEP, GRID-Arendal & Zoi (2011), ENVSEC
Endnote 81 (PDF p. 91): "The annual average water formation in Afghanistan section of the Amu Darya basin is estimated from 6 to 17 km3 depending on the source of data." The map on PDF p. 15 shows "Rivers of Northern Afghanistan: 6.1". The report was funded by Finland's Ministry for Foreign Affairs, with Norway's support to GRID-Arendal.

### 2.10 Rycroft & Wegerich (2009)
We read the table in its Russian translation (Dukhovny, 2008, Table 1, p. 90); the English original on Southampton ePrints refused automated download. It shows the ICWC figure "(Духовный, без даты)" as 8.06 km³ for "Афганистан и Иран" and SPECA's November 2001 Diagnostic Report as 21.6 km³.

### 2.11 Karim et al. (2024)
- Table 5 (p. 11): Panj–Amu basin water yield 16.0 BCM within Afghanistan (92,041 km²). The text adds: "The water yield from Panj-Amu basin is about 42.7 BCM comprising 16.0 BCM within Afghanistan and 26.7 BCM in the neighbouring Tajikistan".
- Model and data: GR4J/GR4JSG in eWater Source, calibrated 2008–2015 and validated 2016–2020. The Panj–Amu basin is calibrated at Pul-i-Bangi (4,287 km²), with daily NSE 0.36/0.24 and PBias −6.41%/23.6% (Table 4, p. 10).
- Uncertainty range: none given.
- Data availability: "All data will be available if the manuscript is selected for publication." No code is released.
- Funding: Australian DFAT and CSIRO.
- The 37.5% is our division (16.0/42.7 = 37.47%). It is a share of a domain without the Vakhsh, not of flow at Kerki.

### 2.12 Faizee, Faqiryar, Mohamed & Sehring (2026)
pp. 7–8: "The Scientific Information Centre … (SIC ICWC) estimates that approximately 74% of the Amu Darya's surface water originates in Tajikistan, 13–15% in Afghanistan, 8.5% in Uzbekistan, and 1.7% in Turkmenistan." No source is given for this. The report also states that the Panj has "roughly 42% of its catchment in Afghanistan and 58% in Tajikistan (Rosenthal, 2009)". The listed Rosenthal (2009) is an *Oxford Handbook on the United Nations* chapter on ECOSOC, and we could not trace the figure to it. The report makes no estimate of its own.

### 2.13 Searched, no share figure found
Faizee, Forss, Klimes & Goldie Ryder (2026, SIWI): the canal "could divert an estimated 8–20 percent", but no contribution share. Olsson et al. (2009): the Vakhsh "about 25%" (as cited by Faizee et al.), with no Afghan figure seen. Horsman (2008): "nearly a quarter of the river's 79 km3 flow (Ahmad & Wasiq, 2003)", which is secondary. The FAO/AIMS Watershed Atlas gives only shares of Afghanistan's own flow. We found no separate Zoi, UNECE, SDC or Blue Peace figure beyond 2.1 and 2.9.

### 2.14 Treaty note (prompted by the steering message)
The 1958 USSR–Afghanistan Protocol on the integrated utilisation of the frontier section of the Amu Darya (FAOLEX LEX-FAOC054537) contains no volume allocation. Article 3 provides that "the parties shall additionally agree about principles, volumes, terms and other conditions" after the techno-economic report. This is consistent with the rulebook's treatment of the "9 km³" figure. The 1946 Frontier Agreement (UNTS vol. 31, No. 476; English copy on CAWater-Info) fixes the Amu Darya and navigable Pyandzh frontier on the thalweg and assigns islands. Its only water-use terms, in the exchange of notes, concern the Kushka and a Murghab dam; it contains no Amu Darya volume or share. The CAWater-Info English and Russian library indexes returned HTTP 403 to automated requests on 7 December 2026; the Afghanistan section was read.

## 3. Six-criteria comparison (task 4)

Yes means the criterion is met, Partly means partly met, and No or "not stated" means it is not. Recency means the period of the data, not the year of publication.

| Study | Method published | Re-runnable | Gauge-checked | Uncertainty given | Data recency | Panj split stated |
|---|---|---|---|---|---|---|
| Sokolov 2000 (SIC ICWC) | No (paper not found) | No | Not stated | No | Not stated | Partly (numbers, no basis) |
| Dukhovny & Sokolov 2003 | No | No | Not stated | Partly (9.5–13.4 range) | Not stated | No |
| Main Provisions 1996 | No | No | Not stated | No | Not stated | No |
| FAO AQUASTAT 2012 | No | No | Not stated | No | Not stated | No |
| Ahmad & Wasiq 2004 | Partly (compilation, rate-based Badakhshan) | No | Partly (Kunduz, Kokcha) | Partly (range of studies) | 1960s–1970s | Yes (by study) |
| Nathan & Berger 1992 | No | No | Not stated | Partly (range) | Not stated | No |
| Klemm & Shobair 2010 | No | No | Not stated | No | Not stated | No |
| Government of Afghanistan | No | No | Not stated | No | Not stated | No |
| UNEP/Zoi 2011 | No | No | Not stated | Partly (range) | Not stated | No |
| Karim et al. 2024 | **Yes** | No (no code; data on request) | **Yes** (calibrated, daily, one headwater gauge) | No | **2008–2020** | Yes (by territory) |
| **This study** | **Yes** | **Yes** (public on deposit) | **Yes**, except the Afghan Panj bank outside the Kokcha (ungauged) | **Partly** (product and variant spread, not a statistical interval) | 1991–2020 for the products; gauges 1936–1985 | **Yes** (proxy-based, 0.30–0.51) |

**Where this study is weaker, stated honestly:**
- Karim et al. (2024) calibrated a hydrological model against daily gauge data from 2008–2020. We correct uncalibrated gridded runoff with annual ratios from gauges that mostly end by 1978–1992, and the products' monthly skill is poor (NSE below zero at most gauges).
- Our largest and least certain component, the Afghan bank of the Panj outside the Kokcha (7.2–10.3 km³/yr), is ungauged and rests on proxy transfer, much as the low estimates rest on rate-based or unmeasured values.
- Our range is a spread across products, not a probabilistic interval.
- We have not reconciled our figures with Karim et al. on their own domain, where our approximation gives 51.9–58.1% against their 37.5%.
- The repository is private until deposit, so "re-runnable" holds only once it is published.

**Where it is stronger:** it is the only estimate that meets all six criteria at least in part, states its Panj split and its basis, checks the gauged components against observations, and shows the arithmetic by which the published figures can be reproduced.

## 4. What can and cannot be claimed (diplomatic wording)

**Can claim (each sourced):**
1. "The 13–15% figure most often quoted for Afghanistan traces to a 2000 SIC ICWC table (Sokolov, 2000) in which the relevant column reads 'Afghanistan and Iran' and includes the Murgab, Tedjen and Atrek, which do not reach the Amu Darya."
2. "In that table, the Afghan bank of the Panj is credited with 3.2 km³/yr, less than the gauged flow of the Kokcha alone (6.1–6.3 km³/yr, 1964–1978)."
3. "Holding every other entry of that table constant, replacing only its split of the Panj with a split consistent with the gauged Kokcha and this study's proxies raises Afghanistan's share of Amu-reaching flow from 11.5% to 28.3–37.1%. The difference between the published figures is therefore largely a matter of how the border river is apportioned, rather than of how much water forms in Afghanistan."
4. "Earlier assessments compiled by the World Bank note that the Afghan Badakhshan rivers 'have never been measured' and describe their estimated flows as 'grossly under estimated' (Ahmad & Wasiq, 2004, p. 14)."
5. "SIC ICWC's own director held that only catchments connected with the Amu should be counted (Dukhovny, 2008, p. 6), and on that criterion the 2000 table's Afghan entry includes rivers that should be excluded."
6. "This is, to our knowledge, the first published estimate of the Afghan share that states its treatment of the Panj, is checked against gauge records, and releases its code and data." (This is phrased as "to our knowledge" and limited to these three attributes, because Karim et al. (2024) is calibrated and also published its method.)

**Cannot claim:**
- That SIC ICWC, FAO or any institution deliberately understated Afghanistan's share. We have no evidence of intent, and the method of the 2000 table is not available.
- That the 2000 table was produced with Swiss funding. Only the portal that hosts it is SDC-funded, and the 2000 paper predates CAREWIB.
- That FAO's 11.70 km³ comes from Sokolov's table. FAO gives no source, and its 78.46 total matches the 1996 Main Provisions, not the 79.280 total.
- That our estimate is the highest, the only recent one, or definitively "correct". Karim et al. (2024) and the government figure are higher, and Faizee et al. (2026) is more recent, although it offers no estimate of its own.
- That we know the contents of "Rivers of Afghanistan", or the reason for the 2000-to-2003 change.

## 5. Suggested changes (not applied; for the author's approval)

**Research paper**
- §1, para 2: replace "SIC ICWC, as quoted by Faizee, Faqiryar, et al. (2026), gives 13–15%" with the primary citation, Sokolov (2000) as tabulated by SIC ICWC on CAWater-Info: 14.5% for "Afghanistan and Iran" (11.593 of 79.280 km³). Add Dukhovny and Sokolov (2003): 14.50 of 79.280 km³ for Afghanistan alone.
- §3.3 and §4.3: S4 can move from a pure hypothesis to "consistent with the primary table". Suggested sentence: "The SIC ICWC table on which the low figures rest credits the Afghan bank of the Panj with 3.2 km³/yr (Sokolov, 2000), less than the gauged Kokcha alone; replacing only that split reproduces 28.3–37.1% (Section 4.3, Table 5a)." Keep the caution that the 2000 paper's method has not been seen.
- New Table 5a: the decomposition (A0–B5 and the block D row for B5), with the script cited.
- Table 5: add Sokolov (2000), Dukhovny & Sokolov (2003), the 1996 Main Provisions (7.88%), UNEP/Zoi (2011, 6–17 km³) and the government figure with its primary location (Dukhovny, 2008, p. 13). Add a column for the six criteria, or point to the CSV.
- §4.3: add the Ahmad and Wasiq (2004, p. 14) quotation on the unmeasured Badakhshan rivers, and Antonov's (1994) 16 km³ for Panj resources formed in Afghanistan, as reported by SIC ICWC. Our Kokcha plus Afghan-bank volume (12.9–16.3 km³) is close to Antonov's figure.
- §1: correct the "Afghan government ~30% reported by Faizee et al." to cite the policy table and Vinokurov et al. (2023, p. 83).
- §6: add that the 2000 paper and the 2002 SIC ICWC assessment could not be obtained.
- Novelty statement: adopt wording 6 from Section 4.

**Position paper**
- Add one paragraph in a dignified register: "The figure of some 13–15 per cent often attributed to Afghanistan derives from a regional table that combines Afghanistan with Iran, counts rivers that never reach the Amu Darya, and credits Afghanistan's bank of the Panj with less water than a single gauged Afghan tributary carries. Apportioned on the evidence of the gauges, the same table places Afghanistan's share at roughly three-tenths of the river's flow." Cite Sokolov (2000) and this study.
- Avoid any wording suggesting the Swiss development agency funded the low estimate. If the portal is mentioned, describe it neutrally.
- Keep the rulebook's figure (26.77–32.34%) as the headline. The 28.3–37.1% is a reconstruction of another institution's table, not a new estimate.

## 6. References (APA 7)

Scite status: [S] verified by Scite (DOI matched); [P] no DOI or not in Scite, verified by opening the document on 7 December 2026; [T] read in translation or via a secondary reproduction.

- Ahmad, M., & Wasiq, M. (2004). *Water resource development in northern Afghanistan and its implications for Amu Darya basin* (World Bank Working Paper No. 36). World Bank. https://doi.org/10.1596/0-8213-5890-1 [S]
- CAREWIB. (2011). *Central Asia Regional Water Information Base project: Report for the second quarter of 2011*. SIC ICWC. https://cawater-info.net/library/eng/carewib/report_q2_2011_en.pdf [P]
- Dukhovny, V. A. (Ed.). (2008). *Vodnye resursy Afganistana* [Water resources of Afghanistan]. SIC ICWC, CAREWIB. https://www.cawater-info.net/library/rus/carewib/water_resources_afghanistan.pdf [P]
- Dukhovny, V., & Sokolov, V. (2003). *Lessons on cooperation building to manage water conflicts in the Aral Sea Basin* (Technical Documents in Hydrology, PC-CP Series No. 11; SC-2003/WS/44). UNESCO International Hydrological Programme. https://www.cawater-info.net/library/eng/pccp_asb_e.pdf [P; Scite could not verify]
- Faizee, M. H., Faqiryar, J. N., Mohamed, Y., & Sehring, J. (2026). *The Qosh Tepa Canal: Implications for Amu Darya hydrology and regional hydropolitics* [Report]. Water, Peace and Security Partnership. https://www.cawater-info.net/afghanistan/pdf/faizee-et-al.pdf [P]
- Food and Agriculture Organization of the United Nations. (2012). *Irrigation in Central Asia in figures: AQUASTAT survey 2012* (Aral Sea transboundary river basin overview). FAO. https://openknowledge.fao.org/server/api/core/bitstreams/8531eff7-f8d7-46ce-a644-168ea15ab5a5/content [P]
- Karim, F., Penton, D., Aryal, S., Wahid, S. M., Chen, Y., Taylor, P., & Cuddy, S. (2024). Large scale water yield assessment for sparsely monitored river basins: A case study for Afghanistan. *PLOS Water*, *3*(4), Article e0000165. https://doi.org/10.1371/journal.pwat.0000165 [S]
- Klemm, W., & Shobair, S. S. (2010). *The Afghan part of Amu Darya Basin: Impact of irrigation in northern Afghanistan on water use in the Amu Darya Basin*. FAO Investment Centre / UNECE-SPECA. https://www.cawater-info.net/afghanistan/pdf/klemm-shobair.pdf [P]
- Nathan Associates, & Louis Berger International. (1992). *Afghanistan water constraints overview analysis: Final report*. USAID. https://doi.org/10.2458/azu_acku_pamphlet_hd1698_a3_a34_1992 [S]
- Protocol between the Union of Soviet Socialist Republics and Afghanistan on the joint execution of works for the integrated utilization of the water resources in the frontier section of the Amu Darya, 1958. FAOLEX LEX-FAOC054537. https://faolex.fao.org/docs/pdf/bi-54537E.pdf [P]
- Rakhimov, S., & Kamolidinov, A. (2014). From the Aral to Rogun: The water situation in the Amu Darya basin today. *Central Asia and the Caucasus*, *15*(1), 159–177. https://www.ca-c.org/index.php/cac/article/download/1653/1480/2976 [P; Scite could not verify]
- Rycroft, D. W., & Wegerich, K. (2009). The three blind spots of Afghanistan: Water flow, irrigation development, and the impact of climate change. *China and Eurasia Forum Quarterly*, *7*(4), 115–133. https://eprints.soton.ac.uk/360728/ [T; Scite returned a non-matching record, so this is not Scite-verified]
- Scientific-Information Center of the Interstate Commission for Water Coordination. (n.d.-a). *Water resources of Amu Darya River basin* [Web page; table from Sokolov, 2000]. CAWater-Info. Retrieved 7 December 2026, from https://www.cawater-info.net/amudarya-knowledge-base/water_e.htm [P]
- Scientific-Information Center of the Interstate Commission for Water Coordination. (n.d.-b). *Water resources of Afghanistan* [Web page]. CAWater-Info. Retrieved 7 December 2026, from https://www.cawater-info.net/afghanistan/water_e.htm [P]
- Sokolov, V. I. (2000). Opredelenie granits vodosbornykh basseinov transgranichnykh, mestnykh i smeshannogo tipa poverkhnostnykh vodnykh resursov v basseine Aral'skogo morya i ikh kolichestvennaya otsenka [Delineation of the boundaries of transboundary, local and mixed-type surface water catchments in the Aral Sea basin and their quantitative assessment]. In *Razrabotka osnovnykh komponentov politiki MKVK* (Collected papers of SIC ICWC, Issue 2). SIC ICWC. [T; cited from CAWater-Info, original not seen]
- United Nations Environment Programme, GRID-Arendal, & Zoï Environment Network. (2011). *Environment and security in the Amu Darya basin*. ENVSEC. https://zoinet.org/wp-content/uploads/2018/02/AmuDarya-EN-Web.pdf [P]
- Vinokurov, E. (Ed.), Ahunbaev, A., Chuyev, S., Adakhayev, A., & Sarsembekov, T. (2023). *Efficient irrigation and water conservation in Central Asia* (Reports and Working Papers 23/4). Eurasian Development Bank. https://vinokurov.info/wp-content/uploads/2023/11/EDB_2023_Report-4_Irrigation_eng_compressed.pdf [P]

---

## Global literature search additions (30 December 2026)

A systematic global literature search (English, Russian and regional grey literature; archived in `/workspace/amu_publication_prep/global_estimates_search.md`) identified 14 additional country-share or Panj-bank sources not in the original ten-source table, bringing the total to **24 earlier published estimates**. All 14 are scored below on the same seven criteria: 1 = method documented; 2 = data sources named; 3 = Panj split stated; 4 = checked against gauges; 5 = uncertainty quantified; 6 = code and data open; 7 = period stated (Y = 1, P = 0.5, N or – = 0).

| Source | Afghan figure | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Score (of 7) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| Sirozhiddinov (2015), afghanistan.ru / Polpred (opinion, Russian) | Panj only: 11.04 of 31.2 km³ (35.4%) | Y | P | Y | P | P | N | P | 4.0 | Tajik tributary gauges (17.36) + hydropower survey (2.80); Afghan side by difference (Kokcha 5.48, Wakhan ~2.0, other 3.56); '3–5%' uncertainty; observations from 1960. |
| SIC ICWC / CAREWIB (2011), Russian | 13.25–18 km³ | – | – | – | – | P | N | – | 0.5 | Compilation of 'various sources'; also reprints and criticises Klemm & Shobair (27.5%). |
| OECD (2020), prepared with SIC ICWC | 13–20 km³ (11–15 km³ small Amu) | – | – | – | – | P | N | – | 0.5 | Range 'according to different sources'; method not stated. |
| hydrosolutions GmbH (2023), web note | 14.9 km³/yr ('~30%') | – | – | – | – | N | N | – | 0 | Headline ~30% is 14.9 of a drought-reduced 50.7 km³ supply; about 21% of a normal ~70 km³ year. |
| Micklin (2005), *Arid Ecosystems* | 8% | – | P | – | – | N | N | – | 0.5 | Cites McKinney & Akmansoy (1998) and ICAS (1996); no method stated. |
| Nasyrov (2005), *Arid Ecosystems* | 10% | – | – | – | – | N | N | – | 0 | Flow from Afghanistan; no method or source stated. |
| Pöyry Energy / World Bank Rogun ESIA (2014) | 7–8% (7.9% BVO table) | – | P | – | – | N | N | – | 0.5 | Attributed to BVO; matches 1996 Main Provisions (6.18 of 78.46 km³ = 7.88%). |
| CAWater-Info policy brief (n.d., PDF Dec 2012) | 21.5% | – | – | – | – | N | N | – | 0 | Anonymous policy brief; no method or source stated. |
| Rahmatzai (2021; Crossref 2025), *J. Nat. Sci. Kabul Univ.* | 30% | – | – | – | – | – | N | – | 0 | Abstract only (full text behind journal login); method and data not seen. |
| Ibragimova (2025), Carnegie Politika (commentary) | ~30% | – | – | – | – | N | N | – | 0 | Commentary; no method or source stated. |
| Zhupankhan, Tussupova & Berndtsson (2017), *Water* | 22 km³ (27.5%) | – | P | – | – | N | N | – | 0.5 | Repeats Klemm & Shobair (2010). |
| Mohseni (2024), *Studencheskiy forum* | 27.5% (table); ~14% (text) | – | P | – | – | N | N | – | 0.5 | Repeats Klemm & Shobair table while quoting ~14% from MEW in text without reconciling the conflict. |
| Hussain (2026), *Daily Pakistan* (opinion) | ~23% (17 of ~75 km³) | – | – | – | – | N | N | – | 0 | Opinion article; no method or source stated. |
| Taraky (2023), *IJWEMIER* | ~19 km³ | – | P | – | – | N | N | – | 0.5 | Misattributed to Ahmad & Wasiq (2004), who give ~12 km³ (Amu-reaching) and ~17 km³ (all northern rivers). |

### Independent check of the Afghan Panj bank on a common Panj total

Because the Afghan bank of the Panj outside the Kokcha is ungauged, we compared our 12-proxy attribution (0.295–0.514 of the non-Kokcha Panj; median 0.361) against Sirozhiddinov (2015), Antonov (1994, as cited in Dukhovny, 2008), Sokolov (2000) and the gauged Kokcha (6.11 km³/yr, GRDC 1964–1978) on two common Panj totals: Sirozhiddinov's 31.20 km³/yr and our observed Nizhniy Pyandzh mean of 32.32 km³/yr (CA-discharge, 1965–1991).

| Estimate | Afghan Panj total (km³/yr) | Share of 31.20 km³ (%) | Share of 32.32 km³ (%) | Implied non-Kokcha Afghan bank |
|---|---:|---:|---:|---|
| Sokolov (2000), SIC ICWC | 3.20 | 10.3 | 9.9 | Below gauged Kokcha alone |
| Gauged Kokcha alone (GRDC, 1964–1978) | 6.11 | 19.6 | 18.9 | 0.00 km³ (lower bound) |
| Sirozhiddinov (2015), Panj remainder | 11.04 (11.44 at 35.4% of 32.32) | 35.4 | 34.2 (35.4) | 5.56 km³ (21.6% of non-Kokcha Panj; uses Kokcha 5.48) |
| **This study (12 proxies + Kokcha 6.11)** | **13.51–19.01 (on 31.20); 13.84–19.58 (on 32.32)** | **43.3–60.9 (med 48.6)** | **42.8–60.6 (med 48.2)** | **29.5–51.4% (med 36.1%) of non-Kokcha Panj** |
| Antonov (1994, via Dukhovny, 2008) | 16.00 | 51.3 | 49.5 | 9.89 km³ (37.7% of non-Kokcha on 32.32 km³) |

Sirozhiddinov's 11.04 km³/yr (35.4%) sits between the gauged Kokcha floor (6.11 km³) and our 12-proxy range (13.84–19.58 km³ on 32.32 km³), while Antonov's 16.00 km³ sits right beside our proxy median (15.57 km³). Sirozhiddinov's estimate is an opinion-article remainder (so any overestimate in Tajik tributaries lowers the Afghan bank) and uses a lower Kokcha (5.48 vs gauged 6.11–6.28 km³), but it also serves as an honest lower-side check: substituting 11.04 km³ for the Afghan Panj alongside our Kunduz and Afghan remainder would lower Afghanistan's Kerki share to roughly 23–26% — still well above the 13–15% figures.
