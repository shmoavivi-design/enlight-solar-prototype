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
Pattern id: P-SITE2
Pattern type: many inverters at the same site low at the same time, on many different days
Plant: 2
Inverters (21): 4UPUqMRk7TRMgml, 81aHJ1q11NBPMrL, 9kRcWv60rDACzjR, Et9kgGMDl729KT4, IQ2d7wF4YD8zU1Q, LYwnQax7tkwH5Cb, LlT2YUhhzqhg5Sw, Mx2yZCDsyf6DPfv, NgDl19wMapZy17u, PeE6FRyGXUgsRhN, Qf4GUc1pJu5T6c6, Quc1TzYxW2pYoWX, V94E5Ben1TlhnDV, WcxssY2VbP4hApt, oZ35aAeoifZaQzV, oZZkBaNadn6DNKz, q49J1IKaHRwDQnt, rrq4fwE8jgrTyWY, vOuJvMaM2sgwLmb, xMbIugepa2P7lBB, xoJJ8DcxJEcupym
First start: 2020-05-15 07:15:00   Last end: 2020-06-15 13:00:00
Days with an event: 24   Number of events: 174
Event kinds: chronic = daily output below 95% of the neighbouring inverters for at least 3 days in a row; drop = output below 85% of the neighbouring inverters for at least 2 hours
Typical hours of the events: 10:15-14:00
Expected energy: 727,115 kWh   Actual: 110,470 kWh
Energy lost: 616,644 kWh (84.8% below expected)
Equivalent: about 112.1 days of a full inverter's production
Severity: high (low < 2,000 kWh, medium 2,000-5,500, high > 5,500)

=== EXCERPTS ===
[NREL, p. 84, §9.4] section: 9.4 Data Presentation
9.4 Data Presentation Good reporting is essential to obtain value from monitoring data.In the field of PV plant operations, operations quality is determined by ( 1) the ratio of the amount of energy harvested to the potential amount of energy available for a particular plant and (2) plant equipment availability over time. Given this definition, keeping the plant up and running at its peak operating point requires accurate performance measurements, the ability to easily pinpoint issues, and prompt cost-effective repair of defects. Active plant monitoring is essential , and the quality of the monitoring system itself is fundamental to the overall quality of the plant. Reports should include the following information: • Site name, location, size of PV plant, other reference information • Insolation (onsite or satellite data, plane of array, kWh/m2),t emperature (ambient, module) • Real power and energy delivery (kW, kWh) • Peak power delivery (kW) • Other advanced meter data such as reactive power (kVAR) • Estimate of power that should have been produced and PR • Time-based a vailability; energy- based a vailability • Inverter e fficiency, balance -of-system e fficiency • Measurement of soiling, if any.

[NREL, p. 9, §4] section: 4 Definitions
PV m aintenance includes the following four types of maintenance procedures: 1. Administration of m aintenance: This overlaps with “administration of operations” and ensures effective implementation, control, and documentation of maintenance s ervices and results. Administration includes establishing budgets and securing funds for preventive maintenance; establishing reserves or lines of credit for corrective maintenance; planning services to avoid conflict with system operation or operations at the customer site; correspondence with customers; selection and contracting with service suppliers and equipment manufacturers; record keeping; enforcement of warranties; providing feedback to designers of new systems; and reporting on system performance and the efficacy of the O&M program. 2. Preventive maintenance: Scheduling and frequency of preventive maintenance is set by the operations function and is influenced by a number of factors, such as equipment type, environmental conditions at the site (e.g., marine, snow, pollen, humidity, dust, wildlife), and warranty terms. Scheduled maintenance is often carried out at intervals to conform to the manufacturers’ recommendations,as required by the equipment warranties. 3. Corrective maintenance: Required to repair damage or replace failed components.It is possible to perform some corrective maintenance such as inverter resets or communications resets remotely.Also, less urgent corrective maintenance tasks can be combined with scheduled, preventive maintenance tasks.

[NREL, p. 74, §9] section: 9 System Monitoring, Software Solutions, and Data
9 System Monitoring, Software Solutions, and Data Management The three main areas of best practices for system monitoring are the following: data presentation, quality of monitoring equipment, and transparency of measurement protocols and procedures. The approach to monitoring and associated cost depends on the revenue associated with the performance of the asset. IEC 61724 classifies monitoring systems (A, B, C); the O&M related to monitoring depends on the system class (IEC 1998). Data arevaluable ,and it should be established who owns the monitoring data and who will have access to the data and for what purpo se. Data analysis is a powerful tool for understanding PV system performance, but it is fundamentally limited by the quality of sensors and models being us ed, in addition to the condition of the array. The objective of monitoring is to provide enough information to accomplish an “energy balance” accounting for the amount of solar resource available and the losses in each energy conversion process up to delivery at the point of interconnection.Advanced operation of a PV plant such as modulating output or power factor can confound the drawing of conclusions from monitored data. A monitoring system should account for clipping of output due to high DC -to-AC ratio, interconnect limits, and called -for curtailment or any other reason.

[NREL, p. 91, §10.1] section: 10.1 O&M Contract and Performance Guarantee
10.1 O&M Contract and Performance Guarantee Detailed contract terms are beyond the scope of this document. However, it is important to define the parameters for the O&M of a PV project during its life. As stated earlier, these conditions must, as a minimum, cover the maintenance requirements to ensure compliance with the individual component warranties and EPCs or the installer’s contract guarantee. Most contracts will specify a fixed cost for plant operations, standard preventive maintenance , and agreed-upon response time, with additional fees for corrective maintenance and non -covered services. So-called “performance contracts” cite KPIs,which are agreed -to measures of whether the contracted-for level of performance is achieved or not.It is sometimes required for third -party- owned systems to provide a guarantee for the energy yield output and/or the availability of the PV system when plant operations are included in the contract or an O&M provider is not well known or does not have significant financial backing.It is also possible for the system warranty 91 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.

[NREL, p. 50, §6.5] section: 6.5 PV Plant Operations
6.5 PV Plant Operations PV systems are often thought of as passive systems without much “operation” as a conventional fossil-fuel engine.However, operations programs that consisted largely of delivering solar power whenever it was available are becoming obsolete. PV system operations is a growing field because increasing PV penetration into the larger utility system and an emerging market for ancillary services (e.g., dispatch of storage, sourcing reactive power, curtailment of output) require more system interaction on an ongoing basis.Plant operations include forecasting outpu t, scheduling maintenance operations, creating a spare parts inventory (either in stock onsite or in supplier’s consignment stock),and inspecting work and approving invoices. Meanwhile, operations include any day- to-day operation of the system to maximizepower delivery ,assess performance and trends, operate grid interface ,manage curtailments, or adjust settings such as power factor.

[NREL, p. 85, §9.6] section: 9.6 Transparency of Measurement Protocols and Procedures
9.6 Transparency of Measurement Protocols and Procedures The benefits of adopting open standards for information and communication are well- established. As it relates to the quality of the solar monitoring system, open standards are applied at four levels: 1. Device communication and plant sensor readings 2. Data collection and storage at the plant 3. Information transmission from the plant to the information data store 4. Information access to the data store from applications. High- quality monitoring systems can be built with proprietary methods that encourage lock- in to a single vendor.But a standard information model used across all four levels ensures high fidelity and eliminates poor or inconsistent mappings from one model to another.A standard information model allows systems to be compared to one another, independent of the monitoring 85 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.
