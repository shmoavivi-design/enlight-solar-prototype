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
### <event id> - <one-line title>
**מה קרה:** ...
**גודל האובדן:** ...
**סיבות אפשריות:** (numbered, each with a citation)
**בדיקות מומלצות:** (numbered, each with a citation)


=== FACTS ===
Event id: E001
Plant: 1
Inverter: bvBOhCH3iADSZry
Type: a persistent weakness: daily output below 95% of the neighbouring inverters for at least 3 days in a row
Start: 2020-05-23 08:00:00   End: 2020-06-17 15:00:00
Expected energy: 161,953 kWh   Actual: 149,184 kWh
Energy lost: 12,769 kWh (7.9% below expected)
Severity: high (low < 2,000 kWh, medium 2,000-5,500, high > 5,500)
Other inverters at the same site that were also low at the same time (typical): 0
Missing readings inside the event: 0
Other inverters with an event overlapping in time: 1BY6WEcLGh8j5v7

=== EXCERPTS ===
[NREL, p. 32, §5.9.1] section: 5.9.1 Battery Type
5.9.1 Battery Type There are several types of batteries, each with their own characteristics, including: • Lead a cid o Vented l ead acid (VLA) o Valve r egulated l ead a cid (VRLA) • Lithium-ion o Lithium iron phosphate (LFP) o Lithium nickel manganese cobalt oxide (NMC) o Lithium nickel cobalt aluminum oxide (NCA) o Lithium manganese oxide (LMO) o Lithium titanate (LTO) o Lithium c arbon (LC) • Nickel c admium. In order to discuss applications of batteries to different use cases,it is important to clarify key terms that describe their performance and capacity. A battery can provide a maximum amount of power (kW), and it can store a certain amount of ener gy (kWh).Batteries are generally rated in units of a mp-hours, which,when multiplied by cell voltage (V) ,is energy storage capacity in units of kilowatt- hours. Energy storage systems are also rated by power delivery capacity in units of kilowatts . The power rating is important to determine the rate at which power can be delivered and will vary according to the application and relevant load profiles.The energy rating is also important to determine how long the battery can be discharged and how to program the energy management system. For example, a 10kW/100kWh battery can provide power at a rate of 10kW and stores 100 kWh, so one could discharge the battery at 10 kW (the maximum power) for 10 hours.

[NREL, p. 33, §5.9.2] section: 5.9.2 Battery Use Cases
5.9.2 Battery Use Cases The use cases for batteries in the guide include PV systems. Some of these use cases are more typically applied to standalone battery systems, such as utility-scale frequency regulation or substation- or feeder-level solutions that are implemented by the utilities themselves (Lazard 2016),or commercial or industrial grid -connected batteries that do not have complementary PV systems. Frequency r egulation: Electricity storage has the capability to very quickly source or absorb energy to provide primary frequency regulation services.The value of frequency regulation depends on the needs of the electric utility. Time of use (arbitrage): S torage applications that seek to shift usage of PV-generated electricity from times of PV generation to later times, especially peak usage times when power demand (kW) is at a premium price. Ramp-rate controls: Ramp -rate controls using batteries are a good thing in grid-connected applications anda necessity for small grids such as an island or village power system. A growing number of jurisdictions are issuing regulations to stage ramp-up of solar power in the morning, ramp-down in the evening, and manage PV fluctuation throughout the day.Such controlled rates of change allow that ramping up conventional generators in a small grid (10–25 min) will be needed as the PV share of generation increases in general.

[NREL, p. 71, §8.4] section: 8.4 Insurance
8.4 Insurance A good O&M contract and good insurance coverage are the two keys to mitigate any financial risk. O&M program best practices can have a positive impact on reducing insurance losses, thus reducing premiums paid for insurance.An insurance engineer and underwriter shoul d be engaged to evaluate a facility (or the design for a yet-built system), including the O&M program, to quantify loss potential and estimate insurance coverage and costs. This review also provides a better understanding of risks that might impact the performance of a PV plant. Insurance products that may be of interest to the owner (which are different than coverages that an O&M provider should have at a minimum) are outlined by EPRI (2015). The three categories of insurance are “Property,” “Liability,” and “Business Interruption” insurance. Property Insurance protects against loss damage to land, buildings and equipment and is often combined with Casualty Insurance that protects businesses from injuries and crimes . These policies are often the expanded t o offer coverages for equipment not on the premises; liability for the cost of harm caused to others; and perhaps for major equipment failure. What is included and excluded from policy offerings should be carefully evaluated.

[NREL, p. 71, §8.4] section: 8.4 Insurance
A relatively new offering is Energy Production Insurance, also known as a “Solar Revenue Put,” which pays the difference if a solar power plant fails to reach an agreed-upon output, perhaps 80% to 95% of expected output.Such insurance allows projects to get 10 % or 15% more debt financing (lower debt coverage ratio, less equity financing) and at lower interest rates because it reduces risk and guarantees the project cash flow necessary to meet the requirements of lenders. A performance assessment is conducted to set expected output and put a price on the risk to 71 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.

[NREL, p. 72, §8.4.1] section: 8.4.1 Insurance Checklist
8.4.1 Insurance Checklist For small commercial or residential PV systems the home- owners insurance extends property and liability coverage to the PV array. Regardless of system size utilities may require specified levels of insurance coverage. For stand- alone utility or distributed-generation PV systems insurance considerations include the following. Property insurance: coverage commensurate with value of buildings, equipment, or improvements to a property; might also cover against other risks if included or unless excluded. Commercial general liability insurance: in a form covering all actions by owner or contractors, written on an occurrence basis, including coverage for products and completed operations, independent contractors, premises and operations, personal injury, broad form property damage, and blanket contractual liability: Large utility scale systems may have coverage limits of $30 million, to cover against liability of a wildfire, for example. Smaller rooftops ground mount systems may carry $1,000,000 per occurrence, $2,000,000 aggregate; covers negligence claims, settlements, and legal costs 72 This report is available at no cost from the National Renewable Energy Laboratory (NREL) at www.nrel.gov/publications.
