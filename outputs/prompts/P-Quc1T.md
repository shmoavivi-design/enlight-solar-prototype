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
Pattern id: P-Quc1T
Pattern type: one inverter with underperformance events on several different days
Plant: 2
Inverters (1): Quc1TzYxW2pYoWX
First start: 2020-05-15 16:45:00   Last end: 2020-06-17 15:15:00
Days with an event: 32   Number of events: 22
Event kinds: chronic = daily output below 95% of the neighbouring inverters for at least 3 days in a row; drop = output below 85% of the neighbouring inverters for at least 2 hours
Typical hours of the events: 08:00-14:45
Expected energy: 115,564 kWh   Actual: 79,867 kWh
Energy lost: 35,698 kWh (30.9% below expected)
Equivalent: about 6.5 days of a full inverter's production
Severity: high (low < 2,000 kWh, medium 2,000-5,500, high > 5,500)
Days with a problem alone: 15; days as part of a site event: 17
Other inverters with an event overlapping in time: 4UPUqMRk7TRMgml, 81aHJ1q11NBPMrL, 9kRcWv60rDACzjR, Et9kgGMDl729KT4, IQ2d7wF4YD8zU1Q, LYwnQax7tkwH5Cb, LlT2YUhhzqhg5Sw, Mx2yZCDsyf6DPfv, NgDl19wMapZy17u, PeE6FRyGXUgsRhN, Qf4GUc1pJu5T6c6, V94E5Ben1TlhnDV, WcxssY2VbP4hApt, oZ35aAeoifZaQzV, oZZkBaNadn6DNKz, q49J1IKaHRwDQnt, rrq4fwE8jgrTyWY, vOuJvMaM2sgwLmb, xMbIugepa2P7lBB, xoJJ8DcxJEcupym

=== EXCERPTS ===
[NREL, p. 74, §9.1] section: 9.1 DC Array Inspection
9.1 DC Array Inspection Because of the inherent inaccuracies of data monitoring alone, it is common to implement a secondary check of the DC array to detect string- and module -level faultsthrough periodic inspection and testing.The two main methodologies used for these inspections are manual electrical testing and aerial thermal- imaging inspections.

[NREL, p. 76, §9.1.2] section: 9.1.2 Aerial Thermal Imaging
9.1.2 Aerial Thermal Imaging Aerial thermal imaging inspections refer to the collection and processing of image data collected by aerial sensors with the goal of detecting string, module,and sub- module faults in the array. By detecting thermal variations between modules, any critical defect that is causing a reduction in module efficiency can be detected, in addition to the proactive detection of hot spots and potential fire risks (Figure 20) .These inspections can be performed instead of manual electrical testing as part of annual preventative maintenance and can also be used for system commissioning,end- of-warranty inspections, and infrared inspection of AC substation. Aerial thermal imaging can be performed using manned survey aircraft or unmanned a erial vehicles (UAV s). The quality of the assessment depends largely on the imaging and post - processing systems that are used.T hese systems should have the following characteristics (according to Rob Andrews of Heliolytics Inc. in a 2016 communique called “DC A ssessment Proposed B est P ractice” provided in a review of this Best Practices document.) • Thermal detector sensitivity of <0.02°C and frame integration time of <2 ms • Thermal wavelength imager ground resolution of 19 cm/pixel or better ; visible wavelength imager ground resolution of 3cm/pixel or better 76 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.

[NREL, p. 74, §9.1.1] section: 9.1.1 Manual Electrical Testing
9.1.1 Manual Electrical Testing Manual electrical testing such as open-circuit voltage, operating current, or field I-V curve tracing is used as a method to detect faults in the DC system that the monitoring system is not able to detect. The accuracy of testing equipment is limited by the combined accuracy of irradiance, temperature, and electrical sensors, and in the case of I -V tracing,it is limited to around 5% for standard field units.This testing reveals only defects that are currently causing significant module failure, and it will not detect hot -spot defects that are not currently causing significant electrical degradation of the module. However, these signatures can be important for understanding underlying module-quality issues, in addition to allowing early detection of possible fire risks. Figure 18 shows a module that shows physical damage and compromi sed electrical insulation even though the module continues to perform electrically. 74 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.

[NREL, p. 13, §5.2] section: 5.2 Central, String, DC-Optimized, or Micro-Inverter Configuration
inverter and string inverter than it is for a central inverter. The different types of inverters have different failure and replacement profiles and different effects on production. Table 1. Cost of String, DC-Optimized, Central, and Micro- Inverter Replacement (Feldman et al. 2018 Inverter Types 20- Year Replacement Cost ($/W) String Inverter $0.25 (estimated as 2x factory price) DC Optimizer/Inverter $25 Central Inverter $0.14 (2x factory price) Micro-Inverter $0.40 Inverter reliability continues to increase for all types of inverters , with 10-year warranties now commonly available and 20- year extended warranties/service plans also gaining prevalence. However, a sound O&M plan should account for inverter failure because it is one of the most frequent causes of PV system performance loss (EPRI 2010). The best preventive maintenance for the i nverters would be to perform the manufacturer’s required maintenance—to include ,but not limitto , re-torqueing current-carrying conductor fasteners (screw lugs on terminal blocks) and thermal imaging of electrical connections and components. Inverter air filters will take in grass and dust during mowing, high winds,or dusty conditions ,and the O&M plan should establish a timeframe when the grass- cutting is done and schedule a preventive filter swap/cleaning to follow such dusty conditions . A technician will be dispatched faster to service a central inverter (see Appendix C for corrective maintenance choices for both string and central inverters), whereas failures of micro -inverters, and to a lesser extent string inverters , can be delayed until a scheduled visit because their impact on the performance of a large plant is incremental.

[NREL, p. 12, §5.2] section: 5.2 Central, String, DC-Optimized, or Micro-Inverter Configuration
5.2 Central, String, DC-Optimized, or Micro-Inverter Configuration O&M depends onthe topologyof the inverter system: micro-inverters on each module, string inverters on series strings of modules, DC-optimized inverters that combine elements of both topologies, or larger central inverters. The cost per w att of capacity is much higher for a micro - 2 Accessed August 2016. http://community.energycentral.com/community/t -d/managing-risk-transformer- failures 12 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.

[NREL, p. 115, §Appendix B] section: Appendix B. PV O&M Cost Model Preventive Maintenance  Service
Service Name Service Description Service O&M Interval Service Warranty Applicable Category Category Provider Type Unit Perform performance test: measure incident sunlight and simultaneously observe temperature and energy output; calculate PV Performance module efficiency as a Testing Inverter Annual Inspector N/A testing function of temperature and calculate the balance-of- system efficiency; compare readings with diagnostic benchmark (original efficiency of system) Overvoltage surge Test overvoltage surge suppressor suppressors in inverter Testing Inverter 5 Years Inverter specialist Inverter Inverter testing Test output of modules that exhibit cracked glass, Module output bubble formation oxidation Testing PV module 5 years Journeyman Modules testing of busbars, discoloration of electrician N/A busbars, or PV module hot spots (bypass diode failure) Test modules showing Module testing corrosion of ribbons to Testing PV module 5 years Journeyman electrician N/A Modules junction box Combiner box DC circuit test and Testing Electrical Annual PV module/ N/A Combiner box inspection combiner-box inspection array specialist Module electrical PV module electrical PV module connection connection check Testing Electrical 5 years PV module/ array specialist N/A testing Grounding hardware Check grounding hardware Testing Electrical Annual Master electrician N/A Structure testing Battery Condition or capacity testing Test battery capacity Testing Battery study Electrician N/A Battery bank dependent 115 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.
