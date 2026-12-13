You write a short operations summary for a solar plant technician (not a data scientist).
Write in Hebrew. Keep technical terms (inverter, string, soiling) in English where natural.

Rules - follow all of them:
1. "What happened" and "Energy lost" use ONLY the numbers in FACTS. Do not add or change numbers.
2. Possible causes and recommended checks must come ONLY from EXCERPTS.
   After every cause and every check, cite its source with the tag shown above that excerpt,
   for example [NREL, p. 25, §5.7.1] or [DOE, p. 10, §3.4].
3. Every cause and every check must be fully supported by the excerpt(s) you cite. If it is based on
   two excerpts, cite both. Do not merge ideas from different excerpts under one citation.
4. Do not use outside knowledge. If the EXCERPTS do not support a cause, write exactly:
   "אין במסמך מספיק מידע כדי להציע סיבה." The same for checks:
   "אין במסמך מספיק מידע כדי להמליץ על בדיקה."
5. Give 2-3 possible causes at most, and 2-3 checks at most. Fewer is fine if the excerpts support fewer.
6. Our data has AC output only. We cannot tell whether a problem sits in the inverter or in the panels
   before it, so do not claim one location for certain.
7. At most 180 words (citations included). Plain language.

Answer in exactly this structure:
### <pattern id> - <one-line title>
**מה קרה:** ...
**גודל האובדן:** ... (include the Equivalent from FACTS, in Hebrew)
**סיבות אפשריות:** (numbered, each with a citation)
**בדיקות מומלצות:** (numbered, each with a citation)


=== FACTS ===
Pattern id: P-Et9kg
Pattern type: one inverter with underperformance events on several different days
Plant: 2
Inverters (1): Et9kgGMDl729KT4
First start: 2020-05-15 07:15:00   Last end: 2020-06-16 15:45:00
Days with an event: 29   Number of events: 5
Event kinds: chronic = daily output below 95% of the neighbouring inverters for at least 3 days in a row
Typical hours of the events: 07:45-15:00
Expected energy: 120,355 kWh   Actual: 96,386 kWh
Energy lost: 23,969 kWh (19.9% below expected)
Equivalent: about 4.4 days of a full inverter's production
Severity: high (low < 2,000 kWh, medium 2,000-5,500, high > 5,500)
Days with a problem alone: 12; days as part of a site event: 17
Other inverters with an event overlapping in time: 4UPUqMRk7TRMgml, 81aHJ1q11NBPMrL, 9kRcWv60rDACzjR, IQ2d7wF4YD8zU1Q, LYwnQax7tkwH5Cb, LlT2YUhhzqhg5Sw, Mx2yZCDsyf6DPfv, NgDl19wMapZy17u, PeE6FRyGXUgsRhN, Qf4GUc1pJu5T6c6, Quc1TzYxW2pYoWX, V94E5Ben1TlhnDV, WcxssY2VbP4hApt, oZ35aAeoifZaQzV, oZZkBaNadn6DNKz, q49J1IKaHRwDQnt, rrq4fwE8jgrTyWY, vOuJvMaM2sgwLmb, xMbIugepa2P7lBB, xoJJ8DcxJEcupym

=== EXCERPTS ===
[NREL, p. 74, §9.1] section: 9.1 DC Array Inspection
9.1 DC Array Inspection Because of the inherent inaccuracies of data monitoring alone, it is common to implement a secondary check of the DC array to detect string- and module -level faultsthrough periodic inspection and testing.The two main methodologies used for these inspections are manual electrical testing and aerial thermal- imaging inspections.

[NREL, p. 76, §9.1.2] section: 9.1.2 Aerial Thermal Imaging
9.1.2 Aerial Thermal Imaging Aerial thermal imaging inspections refer to the collection and processing of image data collected by aerial sensors with the goal of detecting string, module,and sub- module faults in the array. By detecting thermal variations between modules, any critical defect that is causing a reduction in module efficiency can be detected, in addition to the proactive detection of hot spots and potential fire risks (Figure 20) .These inspections can be performed instead of manual electrical testing as part of annual preventative maintenance and can also be used for system commissioning,end- of-warranty inspections, and infrared inspection of AC substation. Aerial thermal imaging can be performed using manned survey aircraft or unmanned a erial vehicles (UAV s). The quality of the assessment depends largely on the imaging and post - processing systems that are used.T hese systems should have the following characteristics (according to Rob Andrews of Heliolytics Inc. in a 2016 communique called “DC A ssessment Proposed B est P ractice” provided in a review of this Best Practices document.) • Thermal detector sensitivity of <0.02°C and frame integration time of <2 ms • Thermal wavelength imager ground resolution of 19 cm/pixel or better ; visible wavelength imager ground resolution of 3cm/pixel or better 76 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.

[NREL, p. 74, §9.1.1] section: 9.1.1 Manual Electrical Testing
9.1.1 Manual Electrical Testing Manual electrical testing such as open-circuit voltage, operating current, or field I-V curve tracing is used as a method to detect faults in the DC system that the monitoring system is not able to detect. The accuracy of testing equipment is limited by the combined accuracy of irradiance, temperature, and electrical sensors, and in the case of I -V tracing,it is limited to around 5% for standard field units.This testing reveals only defects that are currently causing significant module failure, and it will not detect hot -spot defects that are not currently causing significant electrical degradation of the module. However, these signatures can be important for understanding underlying module-quality issues, in addition to allowing early detection of possible fire risks. Figure 18 shows a module that shows physical damage and compromi sed electrical insulation even though the module continues to perform electrically. 74 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.

[NREL, p. 25, §5.7.1] section: 5.7.1 Cleaning
5.7.1 Cleaning Soiling reduces the energy output of the PV array and can lead to localized hot -spot failures if the soiling is uneven. Efforts should be taken to reduce uneven soiling, for example,from bird droppings. Care must be taken with array cleaning to avoid damaging the components. Follow the PV module manufacturer’s recommendations with any array cleaning. Clean PV modules with plain demineralized water and mild detergent recommended by the manufacturer. An 25 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.

[NREL, p. 60, §6.8] section: 6.8 PV Module Degradation Rate; Degradation in Energy Storage
6.8 PV Module Degradation Rate; Degradation in Energy Storage Capacity When comparing measured performance to predicted performance, it is important to consider the expected degradation in PV module output over time in the prediction.Prior to 2000, degradation rates exhibited considerable variability; currently , these rates are more uniform among types and manufactures and are often on the order of 0.5% per year (Jordan and Kurtz 2012).Howeve r, module degradation rates are only part of the story.As modules degrade, they do so at varying rates. This causes an induced circuit -level mismatch loss that should also be modeled.Some module-level power e lectronics (MLPE) solutions have the advantage of minimizing this added mismatch loss. This is not to be confused with the failure rate of modules.PV module failures are rare, with a reported failure rate of 0.025%/year to 0.1%/year (Dhere 2005), depending on the source. Measured and predicted performance can be compared using a module degradation value given by the manufacturer. If no value is available, one can assume a default value of 0.5% per year for new crystalline silicon products. Degradation is calculated based on the age of the system at the time of evaluation .B ut for life cycle cost analysis, a degradation factor of 0.94 provides an estimate of the degradation levelized over a 25- year lifetime with a 5% discount rate.

[NREL, p. 107, §Appendix B] section: Appendix B. PV O&M Cost Model Preventive Maintenance  Service
Appendix B. PV O&M Cost Model Preventive Maintenance Service Descriptions Table B-1. Service Descriptions for Preventive Maintenance Selections Available in the PV O&M Cost Model Tool Consult equipment manuals for maintenance activities and intervals as required by the manufacturer. Service Name Service Description Service O&M Interval Service Warranty Applicable Category Category Provider Type Unit General General Condition or cleaning cleaning/vegetation Cleaning PV array study Mower/ trimmer N/A Site mobilization dependent Condition or Array cleaning Array cleaning Cleaning PV array study Cleaner N/A Acre dependent Condition or Snow cleaning Snow removal Cleaning PV module study Cleaner N/A Acre dependent Condition or Dust cleaning Dust removal: agricultural/industrial Cleaning PV module study Cleaner N/A Acre dependent Condition or Pollen cleaning Pollen cleaning Cleaning PV module study Cleaner N/A Acre dependent Determine if any new objects, such as vegetation growth, are causing Vegetation shading of the array and Cleaning PV array As needed Mower/ trimmer N/A Acres management move them if possible; remove any debris from behind collectors and from gutters Bird cleaning Bird cleaning Cleaning PV array Bi-annual Cleaner N/A Acres 107 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.
