"""Company facts and the five-vertical portfolio, taken from the ISEPL Corporate Profile.

Edit facts here; home.py and about.py both read from this module.
"""

FOUNDER = 'Mr. Raja Killada'
FOUNDER_ROLE = 'Founder & Promoter'
FOUNDER_YEARS = '16+'
TEAM_SIZE = 15
IIT_MENTORS = 3
IIT_NAME = 'IIT Roorkee'

TAGLINE = 'Engineering the Five Elements for a Sustainable Future'
MOTTO = ('Build.', 'Protect.', 'Sustain.')

VISION = 'To create a safer, sustainable built environment through innovative engineering.'
MISSION = 'To deliver reliable engineering solutions across Sky, Air, Fire, Water and Earth that protect people and conserve resources.'

SECTORS = ['Industrial & Manufacturing', 'Infrastructure & Commercial', 'Residential & Townships']

# key -> (number, theme, why-this-element line, target sectors, [(solution, description), ...])
VERTICALS = {
    'sky': ('01', 'Overhead Spatial & Acoustic Envelope',
            'The space above and around us: daylight, sound and shelter.',
            'Industrial, Infrastructure & Residential', [
                ('Tubular Daylighting Systems', 'Light pipes channelling glare-free daylight deep indoors while limiting solar heat gain.'),
                ('Architectural & Industrial Acoustics', 'Baffles, ceiling clouds and absorption panels for echo and reverberation control.'),
                ('Tensile Membrane Roofing', 'Lightweight, weather-resistant PVC/PTFE structures for column-free spans.'),
            ]),
    'air': ('02', 'Indoor Environmental Quality (IEQ)',
            'The air we breathe indoors, measured and kept clean.',
            'Residential & Commercial Spaces', [
                ('IAQ Monitoring', 'Real-time sensor networks tracking PM2.5, PM10, CO₂, TVOCs, temperature and humidity.'),
                ('Air Purification & Filtration', 'Multi-stage HEPA filtration that removes fine particulates, allergens, VOCs and airborne pathogens.'),
                ('Whole-Home Fresh Air', 'Positive-pressure, filtered fresh air that treats the entire home as one body of air.'),
            ]),
    'fire': ('03', 'Critical Asset & Hazard Suppression',
             'The energy we must control: protecting assets and lives.',
             'Industrial, Infrastructure & Residential', [
                 ('Electrical & Server Panel Suppression', 'Clean-agent micro-suppression for switchgear cabinets, server racks and data rooms.'),
                 ('Lithium-Ion Battery Suppression', 'Cooling suppression against thermal runaway in BESS enclosures and EV charging hubs.'),
                 ('Firefighting Hardware & ASD Piping', 'Heavy-duty nozzles, self-oscillating monitors and precision aspirating smoke detection piping.'),
             ]),
    'water': ('04', 'Fluid & Thermal Management',
              'The flow that sustains a building: moved, treated and heated.',
              'Industrial, Infrastructure & Residential', [
                  ('WTP & WWTP Engineering & Chemicals', 'Design-to-commissioning of STP, ETP and RO plants, plus specialty membrane chemicals.'),
                  ('Heat Pumps & Industrial Pumps', 'Residential heat pumps (COP up to 4.4) and commercial air-source units from 18 to 102 kW.'),
                  ('Specialty Piping, Fittings & Valves', 'Corrosion-resistant non-metallic piping, fittings, valves and no-weld repair couplings.'),
              ]),
    'earth': ('05', 'Ground & Stormwater Infrastructure',
              'The ground beneath: rain collected, conveyed and returned.',
              'Industrial, Infrastructure & Residential', [
                  ('Surface Drain & Trench Channels', 'Load-bearing linear trench drains for industrial yards, roads and podiums.'),
                  ('PE Manholes & Inspection Chambers', 'Monolithic polyethylene manholes and chambers with high structural durability.'),
                  ('Rainwater Harvesting & Recharge Modules', 'Modular subsurface crates for stormwater attenuation and groundwater recharge.'),
              ]),
}

# Sector-wise deployment matrix: sector -> {element: text}
MATRIX = {
    'Industrial & Manufacturing': {
        'sky': 'High-bay daylighting, factory acoustic baffles, loading-bay tensile canopies',
        'air': 'Air quality solutions focused on occupied offices, control rooms and amenity spaces',
        'fire': 'Switchgear panel suppression, BESS Li-ion protection, oscillating monitors, ASD',
        'water': 'ETP/WTP plants, RO chemicals, process heat pumps, non-metallic valves and piping, no-weld pipe repair',
        'earth': 'Siphonic factory roofs, heavy-duty yard trench drains, chemical-resistant PE manholes, RWH tanks',
    },
    'Infrastructure & Commercial': {
        'sky': 'Terminal concourse daylighting, auditorium acoustics, stadium and plaza roofs',
        'air': 'Real-time AQI monitoring and HEPA purification for offices, hospitals and hotels',
        'fire': 'Data centre and server rack clean-agent suppression, ASD networks, EV hub safety',
        'water': 'Hospitality and hospital hot-water heat pumps, STP/WTP systems, distribution piping',
        'earth': 'Campus and roadway surface drains, PE inspection chambers, stormwater recharge',
    },
    'Residential & Townships': {
        'sky': 'Villa and core daylighting, clubhouse acoustics, terrace and EV parking canopies',
        'air': 'Smart AQI monitors and whole-home purified fresh air for apartments, villas and clubhouses',
        'fire': 'Electrical room panel suppression, basement EV battery safety and ASD piping',
        'water': 'Integrated villa heat pumps, central apartment heat pumps, STP and valves',
        'earth': 'Podium and driveway drain channels, PE manholes, modular rainwater harvesting',
    },
}

PILLARS = [
    ('Specification-driven engineering', 'Technical sizing, simulations, hydraulic calculations and hazard assessments, with reference to applicable standards and benchmarks including BIS, NBC, ECBC, UL/FM and IGBC/LEED.'),
    ('OEM-backed delivery', 'We work with domestic and international manufacturers on product selection and project documentation, including test reports, approvals and BIM/CAD submittals as applicable.'),
    ('Four-stage delivery', 'Project milestones organised around design, supply, erection and commissioning, with an emphasis on coordinated execution and handover.'),
    ('Integrated portfolio', 'Five technical verticals give developers, EPC contractors and facility owners a single point of contact across complementary building systems.'),
]

PHILOSOPHY = [
    ('Strategic Vision', 'Integrating sustainable engineering practices with contemporary technologies and standards, helping developers, EPC contractors, architects and industrial enterprises achieve operational safety, resource efficiency and regulatory compliance.'),
    ('Technology-led Solutions', 'Identifying and delivering specialised products and engineering systems through collaboration with established OEMs and technology providers.'),
    ('Research & Innovation', 'Encouraging technical knowledge development through engagement with IIT graduates and research scholars, supporting the adoption of innovative engineering solutions.'),
    ('Customer Commitment', 'Focusing on application-specific solutions, technical coordination and dependable project execution.'),
]

STAKEHOLDERS = [
    ('Industrial & Manufacturing Clients', [
        '<b>Critical-asset protection</b>: panel and Li-ion BESS suppression, ASD piping',
        '<b>Water &amp; process utilities</b>: ETP/WTP, RO, process heat pumps, non-metallic piping',
        'Specification-driven sizing with reference to BIS, NBC and UL/FM',
    ]),
    ('Corporates, Developers & EPC Contractors', [
        '<b>Single point of contact</b> across five complementary building systems',
        '<b>OEM-backed submittals</b>: test reports, approvals and BIM/CAD, as applicable',
        'Compliance support with reference to ECBC and IGBC/LEED',
    ]),
    ('Bankers & Financial Institutions', [
        'Private limited company under the Companies Act, 2013; GST-registered in Telangana',
        f'Promoter with {FOUNDER_YEARS} years of leadership in national sales, P&amp;L and business development',
        'Diversified across five verticals and three end-markets',
    ]),
]

PARTICULARS = [
    ('Legal entity name', 'Integra Sustainable Enterprises Private Limited (ISEPL)'),
    ('Corporate Identity Number (CIN)', 'U62099TS2026PTC225298'),
    ('GSTIN', '36AAJCI2317J1ZJ (State: Telangana, 36)'),
    ('Founder & Promoter', FOUNDER),
]
