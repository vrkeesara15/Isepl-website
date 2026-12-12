from icons import icon
from layout import head, header, footer, cta_band, ELEMENTS


def prod_card(i, p):
    title, desc, points = p['title'], p['desc'], p['points']
    if p.get('img'):
        cls = ' ' + p['fit'] if p.get('fit') else ''
        bg = f' style="background:{p["bg"]}"' if p.get('bg') else ''
        media = f'<div class="ph{cls}"{bg}><img src="{p["img"]}" alt="{p.get("alt", title)}" loading="lazy"></div>'
    else:
        media = f'<div class="ph icon">{icon(p["icon"])}</div>'
    pts = ''.join(f'<li>{x}</li>' for x in points)
    return f'<article class="prod rv d{i % 3}" id="{p.get("id", "")}">{media}<div class="bd"><h3>{title}</h3><p>{desc}</p><ul>{pts}</ul></div></article>'


def element_page(d):
    k = d['key']
    el = next(e for e in ELEMENTS if e[0] == k)
    h = head(d['meta_title'], d['meta_desc'], 'el-' + k)
    h += header('solutions')
    hero_media = (f'<img src="{d["hero_img"]}" alt="" style="object-position:{d.get("hero_pos", "center")}">' if d.get('hero_img')
                  else '<div class="art art-sky" style="position:absolute;inset:0;z-index:-2"></div>')
    sub = ''.join(f'<a href="#{a}">{t}</a>' for a, t in d['subnav'])
    h += f'''<section class="page-hero">
  {hero_media}
  <div class="wrap">
    <div class="crumbs rv"><a href="index.html">Home</a> / <a href="index.html#solutions">Solutions</a> / {el[1]}</div>
    <div class="chip-el rv">{icon(k)}</div>
    <div class="eyebrow rv">{el[1]} · {el[2]} · {el[4]}</div>
    <h1 class="rv d1">{d['h1']}</h1>
    <p class="lead rv d2">{d['lead']}</p>
    <div class="btn-row rv d3"><a class="btn btn-primary" href="contact.html?interest={k}">Request a Proposal {icon('arrow')}</a><a class="btn btn-ghost" href="#solutions">View solutions</a></div>
  </div>
</section>
<nav class="subnav" aria-label="On this page"><div class="wrap">{sub}</div></nav>
'''
    h += d['body']
    grid_cls = 'prod-grid two' if d.get('two') else 'prod-grid'
    prods = ''.join(prod_card(i, p) for i, p in enumerate(d['products']))
    h += f'''<section class="section soft" id="solutions"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Solutions</div><h2>{d['sol_title']}</h2><p class="lead">{d['sol_lead']}</p></div>
  <div class="{grid_cls}">{prods}</div>
</div></section>
'''
    h += d.get('after', '')
    chips = ''.join(f'<span>{c}</span>' for c in d['apps'])
    h += f'''<section class="section dark" id="applications"><div class="wrap split" style="align-items:start">
  <div class="rv"><div class="eyebrow">Applications &amp; Markets</div><h2>{d['apps_title']}</h2><p class="lead" style="color:#b6c3d6">{d['apps_lead']}</p></div>
  <div class="rv d1"><div class="chips">{chips}</div>
    <div style="margin-top:34px;padding-top:26px;border-top:1px solid rgba(255,255,255,.1)"><div class="eyebrow" style="margin-bottom:12px">Regions served</div><p style="color:#e3eaf3;margin:0">{d['regions']}</p></div>
  </div>
</div></section>
'''
    h += cta_band(d.get('cta_title', f'Let’s discuss your {el[4].lower()} requirements.'),
                  'Tell us about your site and application. We will recommend the right system and take care of design, supply, erection and commissioning.')
    h += footer()
    return h


def steps(items):
    return '<div class="steps">' + ''.join(f'<div class="s rv d{i}"><h3>{t}</h3><p>{p}</p></div>' for i, (t, p) in enumerate(items)) + '</div>'


# ------------------------------------------------------------------ AIR
AIR = dict(
    key='air',
    meta_title='Indoor Environmental Quality & Whole-Home Clean Air | ISEPL',
    meta_desc='Positive-pressure, medical-grade filtered fresh air for premium villas, hospitals, hotels and VIP residences. PM2.5 in single digits, CO2 below 1000 ppm.',
    hero_img='assets/img/air-diffuser-room.jpg', hero_pos='center 30%',
    h1='Clean air in every corner, 24/7.',
    lead='ONEAIR LIVING treats the entire indoor airspace as one body of air, not just pockets around a purifier. Medical-grade filtered fresh air, delivered under gentle positive pressure, keeps outdoor pollution out and refreshes the air inside continuously.',
    subnav=[('approach', 'The ONEAIR approach'), ('how', 'How it works'), ('solutions', 'Solutions'), ('applications', 'Applications')],
    body=f'''<section class="section" id="approach"><div class="wrap split">
  <div class="rv">
    <div class="eyebrow">ONEAIR LIVING · Breathe better, live quieter</div>
    <h2>Air treated as ONE, not in pockets.</h2>
    <p class="lead">Conventional purifiers clean the air near the machine, leaving polluted zones elsewhere. Our whole-space system controls fresh air intake, filters it to medical grade and distributes it evenly, so every room gets the same quality of air.</p>
    <ul class="ticks">
      <li>Fresh, filtered air is gently pushed into the home</li>
      <li>Indoor pressure stays slightly higher than outside, so unfiltered air, dust and pollutants cannot leak in</li>
      <li>Indoor pollutants and CO₂ are continuously diluted</li>
      <li>No hotspots, no stagnant zones and no clutter of portable devices</li>
    </ul>
  </div>
  <div class="media rv d1"><img src="assets/img/air-living-room.jpg" alt="Living room with whole-home fresh air" loading="lazy" style="aspect-ratio:4/4.4"></div>
</div></section>

<section class="section tight warm"><div class="wrap">
  <div class="stats">
    <div class="stat rv"><b>&lt;10</b><span>PM2.5 maintained in single digits (µg/m³), well within the WHO guideline of 15</span></div>
    <div class="stat rv d1"><b>&lt;1000</b><span>CO₂ kept below 1000 ppm (the Pettenkofer limit) for alertness and better sleep</span></div>
    <div class="stat rv d2"><b>100%</b><span>Of the indoor volume treated as one, every room and every corner</span></div>
    <div class="stat rv d3"><b>24/7</b><span>Continuous, silent, energy-efficient operation with real-time monitoring</span></div>
  </div>
</div></section>

<section class="section" id="how"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">How it works</div><h2>Prevention is better than purification.</h2><p class="lead">A compact fresh-air unit outside the living space draws in outdoor air, cleans it and delivers it through discreet ducted or ductless distribution.</p></div>
  {steps([('Draw in & filter', 'Outdoor air passes through multi-stage, medical-grade filtration that captures fine dust, PM2.5, pollen and allergens.'),
          ('Pressurise', 'Filtered air keeps the home at a slight positive pressure, sealing out unfiltered infiltration through gaps, doors and windows.'),
          ('Dilute & monitor', 'Fresh air continuously dilutes CO₂ and VOCs, while sensors track PM2.5 and CO₂ in real time.')])}
  <div class="prod-grid two" style="margin-top:64px">
    <div class="prod rv"><div class="ph"><img src="assets/img/air-unit-wall.jpg" alt="Wall-mounted fresh air unit on a terrace" loading="lazy" style="object-position:center 35%"></div><div class="bd"><h3>Discreet outdoor installation</h3><p>The fresh-air unit mounts on an external wall or terrace, keeping noise and maintenance out of the living space.</p></div></div>
    <div class="prod rv d1"><div class="ph"><img src="assets/img/air-unit-soffit.jpg" alt="Fresh air unit mounted under a balcony" loading="lazy" style="object-position:center 55%"></div><div class="bd"><h3>Fits new and existing homes</h3><p>Designed for apartments and villas, both new builds and older constructions, with ducted or ductless distribution.</p></div></div>
  </div>
</div></section>
''',
    sol_title='Indoor air quality solutions',
    sol_lead='From a single villa to a multi-storey hospital, we design the right combination of fresh air, filtration and monitoring.',
    products=[
        dict(icon='house', title='Whole-home positive-pressure fresh air', desc='The core ONEAIR LIVING system: filtered fresh air for the entire home under gentle positive pressure.',
             points=['Blocks outdoor pollution at the source', 'Even air quality in every room', 'Silent, energy-efficient operation']),
        dict(icon='filter', title='Medical-grade filtration', desc='Multi-stage filtration including HEPA-class media and optional UV-C for anti-pathogen treatment.',
             points=['Captures PM2.5, PM10, pollen and allergens', 'Suitable for clinics and patient areas', 'Easy, scheduled filter service']),
        dict(icon='sensor', title='Real-time IAQ monitoring', desc='Sensor networks tracking PM2.5, PM10, CO₂, TVOCs, temperature and humidity make the invisible visible, with live readings and alerts.',
             points=['Live dashboards for homes and facilities', 'Data to verify WHO-aligned targets', 'Automatic fan-speed control']),
        dict(icon='recover', title='Energy-recovery ventilation', desc='Heat and energy recovery that brings in fresh air while retaining indoor cooling.',
             points=['Lower air-conditioning load', 'Balanced ventilation for large homes', 'Ideal for always-closed, air-conditioned spaces']),
        dict(icon='grid', title='Commercial HVAC air purification', desc='In-duct air scrubbing and filtration upgrades for offices, hotels and hospitals.',
             points=['Duct-mounted filtration and UV-C', 'Retrofit to existing HVAC', 'Continuous particulate mapping']),
        dict(icon='shield', title='Clean-air zones for critical spaces', desc='Higher-pressure, higher-filtration zones for bedrooms, nurseries, ICUs and VIP suites.',
             points=['Tailored air-change rates', 'Positive pressure isolation', 'Independent monitoring per zone']),
    ],
    after='''<section class="section tight"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Sector-wise deployment</div><h2>Indoor environmental quality, by sector.</h2></div>
  <div class="panel on" style="grid-template-columns:repeat(3,1fr)">
    <div class="app c-air rv"><span class="dot"><i></i>Infrastructure &amp; commercial</span><h4>Offices, hospitals, hotels</h4><p>Real-time AQI monitoring and HEPA purification for occupied commercial spaces.</p></div>
    <div class="app c-air rv d1"><span class="dot"><i></i>Residential &amp; townships</span><h4>Apartments, villas, clubhouses</h4><p>Smart AQI monitors, indoor air purification and whole-home filtered fresh air.</p></div>
    <div class="app c-air rv d2"><span class="dot"><i></i>Industrial &amp; manufacturing</span><h4>Occupied areas</h4><p>Focused on occupied offices, control rooms and amenity spaces within industrial sites.</p></div>
  </div>
</div></section>
''',
    apps_title='Built for spaces where air matters most.',
    apps_lead='We focus on premium projects where occupants expect, and notice, the best indoor air.',
    apps=['Premium villas', 'Luxury apartments', 'Hospitals', 'Clinics & wellness centres', 'Premium hotels', 'Politician & VIP residences', 'Offices & workspaces', 'Gyms & studios', 'Schools & learning spaces', 'Retail & commercial'],
    regions='Hyderabad · Bengaluru · Chennai · Pune · Mumbai',
    cta_title='Breathe better at home. Book an air quality consultation.',
)

# ------------------------------------------------------------------ FIRE
FIRE = dict(
    key='fire',
    meta_title='Fire Suppression & Protection | ISEPL',
    meta_desc='Electrical and IT panel fire suppression, lithium-ion battery fire suppression, clean agent systems, fire curtains and fire doors for industrial and commercial buildings.',
    hero_img='assets/img/fire-curtain-hall.jpg', hero_pos='center',
    h1='Stop fire where it starts. Contain it where it spreads.',
    lead='Critical asset and hazard suppression for industrial, infrastructure and residential projects: autonomous microcapsule suppressors, clean-agent panel and lithium-ion battery protection, aspirating smoke detection, fire curtains and rated fire doors.',
    subnav=[('risks', 'Critical risks'), ('autonomous', 'Autonomous suppression'), ('solutions', 'Solutions'), ('standards', 'Standards'), ('applications', 'Applications')],
    body=f'''<section class="section" id="risks"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Critical risks</div><h2>Modern facilities face modern fire risks.</h2><p class="lead">Most fires in commercial and industrial buildings start inside equipment: electrical panels, server racks and battery systems. Targeted, automatic suppression stops them early, before they can spread or force a shutdown.</p></div>
  <div class="stats">
    <div class="stat rv">{icon('panel', ' style="width:34px;height:34px;color:var(--fire);margin-bottom:14px"')}<b style="font-size:1.25rem">Electrical &amp; IT panels</b><span>Overheating, arcing and loose connections inside enclosed panels.</span></div>
    <div class="stat rv d1">{icon('battery', ' style="width:34px;height:34px;color:var(--fire);margin-bottom:14px"')}<b style="font-size:1.25rem">Lithium-ion batteries</b><span>Thermal runaway in battery storage, UPS rooms and EV charging.</span></div>
    <div class="stat rv d2">{icon('server', ' style="width:34px;height:34px;color:var(--fire);margin-bottom:14px"')}<b style="font-size:1.25rem">Data &amp; control rooms</b><span>High-value equipment that cannot tolerate water or downtime.</span></div>
    <div class="stat rv d3">{icon('users', ' style="width:34px;height:34px;color:var(--fire);margin-bottom:14px"')}<b style="font-size:1.25rem">Life safety</b><span>Smoke and fire spread through openings, atriums and escape routes.</span></div>
  </div>
</div></section>

<section class="section soft" id="autonomous"><div class="wrap">
  <div class="split" style="align-items:center">
    <div class="rv">
      <div class="eyebrow">Microencapsulated fire suppression</div>
      <h2>Autonomous suppression, right at the source of ignition.</h2>
      <p class="lead">Stand-by for five years. Activates automatically when heat reaches the trigger temperature. No power supply, no maintenance, no alteration to existing equipment.</p>
      <p>Every product is built from <b>tens of thousands of microcapsules</b>: tiny polymer shells holding an environmentally friendly gaseous fire-suppression agent. When the heat of a fire reaches the activation temperature, the shells burst and release the agent, which <b>displaces oxygen and cools the surface</b> to extinguish the flame where it starts.</p>
      <div class="callout"><b>Think of it as an airbag for electrical panels.</b><p>An extra layer of protection that works locally and autonomously, alongside the fire protection already installed.</p></div>
    </div>
    <figure class="figure rv d1" style="margin:0;background:#3a3d42"><img src="assets/img/fire-capsule-burst.jpg" alt="A microcapsule shell bursting and releasing suppression agent" loading="lazy"><figcaption style="color:#c9ced6">Capsule shell bursts and releases the agent.</figcaption></figure>
  </div>
  <div style="margin-top:60px">{steps([('Stand-by', 'Sealed capsules remain inert for 5 years. No power, no upkeep.'), ('Heat detected', 'Activates at 120 °C (sticker) or 150 °C (cord).'), ('Capsules burst', 'Agent is released throughout the protected enclosure.'), ('Fire suppressed', 'Oxygen displaced and surface cooled; cord prevents re-ignition for 30+ min.')]).replace('class="steps"', 'class="steps four"')}</div>
  <div class="glance rv" style="margin-top:40px">
    <div class="c-air"><b>5 years</b><span>Stand-by with no maintenance</span></div>
    <div class="c-water"><b>−50 to +80 °C</b><span>Operating temperature range</span></div>
    <div class="c-fire"><b>Up to 90%</b><span>Accepted humidity</span></div>
    <div style="--c:#d6312b"><b>A · B · E</b><span>Fire classes suppressed</span></div>
    <div class="c-earth"><b>No power</b><span>Fully autonomous operation</span></div>
  </div>

  <h3 style="margin:70px 0 22px;font-size:1.6rem" class="rv">Product range</h3>
  <article class="cat rv">
    <div class="imgs"><img src="assets/img/fire-sticker.jpg" alt="Sticker-type fire suppressor plate" loading="lazy"><img src="assets/img/fire-classes.jpg" alt="Fire classes A, B and E" loading="lazy" style="max-height:120px"></div>
    <div><h3>Sticker-type fire suppressor</h3><span class="sub">Plate type · models P, 15 and 25</span>
      <p>A miniature, self-contained plate fixed <b>inside</b> a socket, junction box or panel, above the point where a short circuit, overheating or spark may occur. Flexible, light and easy to install in confined spaces; suitable for enclosures rated IP20 or higher.</p>
      <div class="table-scroll"><table class="spec"><thead><tr><th>Model</th><th>Plate size</th><th>Protects enclosure volume</th></tr></thead><tbody>
        <tr><td>P</td><td>30 × 30 mm</td><td>Up to 0.3 L</td></tr><tr><td>15</td><td>45 × 85 mm</td><td>Up to 15 L</td></tr><tr><td>25</td><td>65 × 110 mm</td><td>Up to 25 L</td></tr></tbody></table></div>
      <p class="note">Activation temperature 120 °C · humidity up to 90% · operating range −50 °C to +80 °C · warranty 5 years after installation.</p></div>
  </article>
  <article class="cat rv" style="--accent:#e9a800">
    <div class="imgs"><img src="assets/img/fire-cord.jpg" alt="Cord-type fire suppressor" loading="lazy"><img src="assets/img/fire-panel-cord.jpg" alt="Cord suppressor laid inside an electrical panel" loading="lazy"></div>
    <div><h3>Cord-type fire suppressor</h3><span class="sub">Flexible cord · models MS, 1, 2 and 3</span>
      <p>An elastic cord of variable length, cut to suit the enclosure and laid inside medium to large distribution boxes and electrical panels. A high-temperature-resistant, gas-permeable mesh keeps it strong and flexible and lets the agent release along its full length.</p>
      <div class="table-scroll"><table class="spec"><thead><tr><th>Model</th><th>1 m protects</th><th>Recommended for volumes up to</th></tr></thead><tbody>
        <tr><td>MS</td><td>50 L</td><td>200 L</td></tr><tr><td>1</td><td>100 L</td><td>400 L</td></tr><tr><td>2</td><td>200 L</td><td>800 L</td></tr><tr><td>3</td><td>300 L</td><td>1,200 L</td></tr></tbody></table></div>
      <p class="note">Activation 150 °C · prevents re-ignition for 30+ minutes · 5-year warranty.</p></div>
  </article>
  <article class="cat rv" style="--accent:var(--water)">
    <div class="imgs"><img src="assets/img/fire-paint.jpg" alt="Paint-type fire suppressing coating" loading="lazy"></div>
    <div><h3>Paint-type fire suppressor</h3><span class="sub">Industrial coating · technical data on request</span>
      <p>Turns any coated surface into a fire-suppressing surface. Viscosity, adhesion and working temperature can be adjusted to the requirement, which suits it to industrial use, cable channels and other surfaces that need fire prevention. The same technology can also be applied to tapes, plates, powders and multilayer composites.</p></div>
  </article>

  <div class="split" style="margin-top:50px;align-items:start;gap:40px">
    <div class="rv"><h3>Selection guide</h3><div class="table-scroll"><table class="spec navy"><thead><tr><th>Protected equipment</th><th>Recommended product</th></tr></thead><tbody>
      <tr><td>Wall sockets, switches, small junction boxes</td><td>Sticker P</td></tr>
      <tr><td>Electrical boxes up to 15 L / 25 L</td><td>Sticker 15 / Sticker 25</td></tr>
      <tr><td>Distribution boards, switchgear and control panels, up to 1,200 L</td><td>Cord MS, 1, 2 or 3 (sized per enclosure)</td></tr>
      <tr><td>Cable channels and surfaces needing fire prevention</td><td>Paint-type coating / cord</td></tr></tbody></table></div></div>
    <div class="rv d1"><h3>Where it protects</h3>
      <p><b>Public &amp; commercial:</b> schools, universities, hospitals, shopping centres, museums, warehouses, manufacturing areas and large residential and office buildings.</p>
      <p><b>Industry &amp; transport:</b> automotive and petroleum industries, gas stations, subways, buses and electrical power generation: anywhere electrical wiring exists.</p>
      <div class="chips"><span>Buildings</span><span>Houses</span><span>Factories</span><span>Server rooms</span><span>Sockets</span><span>Switchboards</span><span>Transport</span><span>Underground</span></div></div>
  </div>
</div></section>
''',
    sol_title='Fire suppression & protection solutions',
    sol_lead='Active suppression to stop fire at the source, and passive protection to keep escape routes and compartments safe.',
    products=[
        dict(icon='panel', title='Electrical & IT panel fire suppression', desc='Automatic, self-contained suppression installed inside switchgear, MCC, PLC, server and control panels.',
             points=['Detects and suppresses at the point of origin', 'No external power required', 'Clean agent: no residue, no damage to equipment', 'Direct and indirect discharge options']),
        dict(icon='battery', title='Lithium-ion battery fire suppression', desc='Purpose-designed protection for battery energy storage, UPS battery rooms, EV charging and battery manufacturing.',
             points=['Early detection of off-gassing and heat', 'Suppression and cooling to tackle thermal runaway', 'Rack, cabinet and container level solutions']),
        dict(icon='server', title='Clean agent & inert gas systems', desc='Total flooding systems for data centres, server rooms, control rooms and archives.',
             points=['Safe for occupied spaces', 'No water damage to critical assets', 'Aspirating smoke detection for very early warning', 'Integration with fire alarm and BMS']),
        dict(icon='detect', title='Firefighting hardware, ASD & water networks', desc='Heavy-duty nozzles, self-oscillating monitors, precision aspirating smoke detection (ASD) piping, and engineered water-based protection.',
             points=['Self-oscillating monitors and heavy-duty nozzles', 'ASD sampling networks for very early warning', 'Water mist, sprinkler and hydrant networks with pump rooms']),
        dict(img='assets/img/fire-curtain-accordion.jpg', title='Fire & smoke curtains', desc='Automatic curtains that stay hidden until needed, then deploy to compartmentalise openings, atriums and lobbies.',
             points=['Automatic, accordion, egress and fixed types', 'Tested to EN 1634-1 and EN 12101-1', 'Up to 120 minutes integrity and radiation performance', 'Large openings with no visible barrier']),
        dict(img='assets/img/fire-door-glazed.jpg', title='Fire doors & glazed fire partitions', desc='Rated steel, shaft and glazed fire doors for staircases, lift lobbies, shafts and corridors.',
             points=['30 to 120 minute ratings', 'Tested to IS 3614', 'Single and double leaf, glazed options', 'Standard and custom colours'], fit=''),
    ],
    after=f'''<section class="section" id="standards"><div class="wrap split">
  <div class="media rv"><img src="assets/img/fire-door-red.jpg" alt="Rated steel fire exit door" loading="lazy" style="aspect-ratio:4/3.4"></div>
  <div class="rv d1"><div class="eyebrow">Compliance</div><h2>Designed for code. Tested to international standards.</h2>
    <p class="lead">We select and engineer systems that meet the National Building Code and the latest Part F fire and life safety provisions, together with international test standards.</p>
    <ul class="ticks">
      <li>Fire doors with 30 to 120 minute ratings for stairwells, lift lobbies, shafts and basements</li>
      <li>Fire curtains tested for integrity (E), radiation (EW), insulation (EI) and smoke control (Sa)</li>
      <li>Suppression designed in line with NFPA and relevant IS standards</li>
      <li>Autonomous suppressors referenced to NBC 2016 Part 4 (Fire and Life Safety) and Part 8 (Building Services, electrical installations); they supplement, and do not replace, code-required extinguishers (IS 15683:2018, IS 2190) and gaseous systems (IS 15493)</li>
      <li>Documentation that supports first-time inspection clearance</li>
    </ul>
    <p style="font-size:.88rem;color:var(--muted)">Approvals are project-specific: product test reports, third-party approvals and acceptance by the local fire authority or insurer depend on the site. ISEPL shares available documentation and advises on the approvals needed.</p>
    <div class="chips"><span>NBC 2016</span><span>IS 3614</span><span>IS 15683</span><span>IS 15493</span><span>EN 1634-1</span><span>EN 12101-1</span><span>NFPA</span></div>
  </div>
</div></section>
''',
    apps_title='Protecting industrial and commercial assets.',
    apps_lead='Our fire solutions focus on industrial and commercial facilities where equipment uptime and life safety are critical.',
    apps=['Manufacturing plants', 'Electrical substations & switch rooms', 'Data centres & server rooms', 'Battery energy storage (BESS)', 'UPS & battery rooms', 'EV charging hubs', 'Warehouses & logistics', 'Malls & commercial complexes', 'Hospitals', 'Hotels', 'High-rise buildings', 'Airports & metro'],
    regions='Telangana · Andhra Pradesh · Karnataka · Tamil Nadu · Kerala · Maharashtra · Gujarat',
    cta_title='Protect your panels, batteries and people.',
)

# ------------------------------------------------------------------ WATER
WATER = dict(
    key='water',
    meta_title='Water Pipelines, Treatment & Heat Pumps | ISEPL',
    meta_desc='Special-application pipeline solutions, pipe repair couplings, thermoplastic valves, water treatment engineering and chemicals, and heat pumps for industrial, commercial and residential projects.',
    hero_img='assets/img/water-texture.jpg', hero_pos='center',
    h1='Water that moves safely, stays clean and heats efficiently.',
    lead='Fluid and thermal management for industrial, infrastructure and residential projects: heat pumps and water heating, no-weld pipe repair couplings, corrosion-resistant piping and valves, and STP, ETP and RO engineering.',
    subnav=[('solutions', 'Solutions'), ('heating', 'Heat pumps & water heating'), ('repair', 'Repair without welding'), ('applications', 'Applications')],
    body='',
    sol_title='Pipelines, treatment & heating',
    sol_lead='Three capabilities, one team: distribute water and fluids reliably, treat it to the right standard, and heat it efficiently.',
    products=[
        dict(img='assets/img/thermoplastic-valves.jpg', fit='light', title='Thermoplastic valves & piping', desc='Corrosion-proof ball, butterfly, diaphragm and check valves and piping in PVC-U, PVC-C, PP-H and PVDF for chemical and high-purity lines.',
             points=['100% corrosion resistant: no rust or chemical attack', 'Manual, pneumatic and electric actuation', 'Wide temperature range, −40°C to +140°C', 'Lower total cost of ownership than metal']),
        dict(img='assets/img/coupling-repair.jpg', fit='contain', bg='#212a31', title='Pipe repair & joining couplings', desc='Clamp-on couplings that repair leaks, cracks and corrosion, or join pipes, without welding, threading or flanging.',
             points=['Repair in 15 to 30 minutes', 'No hot work permit, minimal or no shutdown', 'Steel, stainless, ductile and cast iron, HDPE, PVC', 'DN50 to DN300 and larger']),
        dict(icon='valve', title='Special-application distribution', desc='Engineered pipelines for process, chemical, high-purity, chilled and hot water, and fire water networks.',
             points=['Material selection for the medium', 'Flow, pressure and thermal design', 'Instrumentation and flowmeters']),
        dict(icon='treat', title='WTP & WWTP engineering', desc='Design-to-commissioning of STP, ETP and RO plants: filtration, RO/UF, softening, through to water reuse.',
             points=['Process design and equipment supply', 'Modular STP and ETP plants', 'Water reuse and recycling']),
        dict(icon='chem', title='Treatment chemicals', desc='Specialty chemicals for boilers, cooling towers, RO membranes and effluent treatment.',
             points=['Antiscalants and membrane cleaners', 'Cooling and boiler water programmes', 'Dosing systems and monitoring']),
        dict(img='assets/img/heat-pump-outdoor.jpg', title='Heat pumps & water heating', desc='Air-source heat pumps, electric and gas water heaters, condensing units, boilers and storage for every scale of hot water demand.',
             points=['About 4x the heat per unit of electricity', 'Residential heat pumps with COP up to 4.4', 'Commercial air-source units from 18 to 102 kW', 'Electric storage from 45 to 9,464 L']),
    ],
    after=f'''<section class="section" id="heating"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Heat pumps &amp; water heating</div><h2>The right hot water system for every site.</h2>
  <p class="lead">From air-source heat pumps to electric and gas storage heaters, condensing units, boilers and large storage tanks, we match the hot water system to the site, the load and the available energy source.</p></div>
  <div class="split" style="align-items:center">
    <div class="rv">
      <h3>How a heat pump delivers 4x the heat</h3>
      <div class="hp-eq"><div><b>3 kW</b><span>Free heat from ambient air</span></div><i>+</i><div><b>1 kW</b><span>Electricity to the compressor</span></div><i>=</i><div class="out"><b>4 kW</b><span>Hot water output, up to 60 °C</span></div></div>
      <p>Air passes over an evaporator coil and its heat transfers to the refrigerant; the compressor raises its temperature; a heat exchanger passes that heat to the water; the refrigerant expands and the cycle repeats, all year and in any weather.</p>
      <div class="glance" style="grid-template-columns:repeat(2,1fr);margin-top:22px">
        <div><b>55–60 °C</b><span>Heat pump outlet water</span></div>
        <div><b>−7 to 43 °C</b><span>Working ambient range</span></div>
        <div><b>COP 4.4</b><span>Residential heat pump water heaters</span></div>
        <div><b>99.1%</b><span>Max thermal efficiency, condensing gas</span></div>
      </div>
    </div>
    <div class="rv d1" style="display:grid;grid-template-columns:1.4fr 1fr;gap:16px;align-items:end">
      <img src="assets/img/heat-pump-unit.jpg" alt="Commercial air-source heat pump unit" loading="lazy" style="border-radius:var(--radius-lg);box-shadow:var(--shadow-lg)">
      <img src="assets/img/water-heaters.jpg" alt="Residential heat pump water heaters" loading="lazy" style="border-radius:var(--radius-lg);background:#fff;border:1px solid var(--line)">
    </div>
  </div>

  <h3 class="rv" style="margin:64px 0 18px">Commercial air-source heat pumps · 18 to 102 kW</h3>
  <div class="table-scroll rv"><table class="spec"><thead><tr><th>Model (kW class)</th><th>18</th><th>23.3</th><th>37</th><th>47</th><th>77</th><th>102</th></tr></thead><tbody>
    <tr><td>Rated power (kW)</td><td>4.5</td><td>5.5</td><td>8.9</td><td>11</td><td>20.3</td><td>23.4</td></tr>
    <tr><td>COP (W/W)</td><td>4.00</td><td>4.24</td><td>4.16</td><td>4.27</td><td>3.83</td><td>4.36</td></tr>
    <tr><td>Rated hot water output (L/h)</td><td>387</td><td>499</td><td>795</td><td>1,010</td><td>1,673</td><td>2,322</td></tr>
    <tr><td>Compressors (scroll)</td><td>1</td><td>1</td><td>2</td><td>1</td><td>2</td><td>2</td></tr>
    <tr><td>Noise (dB(A))</td><td>~58</td><td>~59</td><td>~62</td><td>~63</td><td>~67</td><td>~73</td></tr>
  </tbody></table></div>
  <p class="disclaimer">380 V 3N~ / 50 Hz · R410A · IPX4. Nominal conditions: dry bulb 20 °C, wet bulb 15 °C, inlet water 15 °C, outlet water 55 °C. Indoor and outdoor models, compatible with existing water tanks.</p>

  <h3 class="rv" style="margin:50px 0 18px">Quick selector</h3>
  <div class="table-scroll rv"><table class="spec navy"><thead><tr><th>Scale / site</th><th>Recommended solutions</th><th>Typical size</th></tr></thead><tbody>
    <tr><td>Single home</td><td>Wall-hung, lowboy or upright electric · gas atmospheric · residential heat pump</td><td>45 – 300 L</td></tr>
    <tr><td>Apartments &amp; small commercial</td><td>Medium-duty electric · residential heat pump water heaters · gas flue damper</td><td>190 – 450 L</td></tr>
    <tr><td>Hotels, hostels, hospitals</td><td>Commercial heat pumps with storage · condensing heaters · boilers</td><td>18 – 102 kW (heat pump)</td></tr>
    <tr><td>Industrial &amp; large process</td><td>Industrial electric · gas heaters · boilers · hot water generators · large storage tanks</td><td>Up to 9,464 L / 586 kW</td></tr>
  </tbody></table></div>
  <div class="stats" style="margin-top:34px">
    <div class="stat rv"><b>45 – 9,464 L</b><span>Electric water heaters, from wall-hung units to industrial 360 kW heaters</span></div>
    <div class="stat rv d1"><b>Up to 212.5 kW</b><span>Gas water heaters with electronic ignition, natural gas or LPG</span></div>
    <div class="stat rv d2"><b>146 – 586 kW</b><span>Boilers and volume heaters, up to 97% efficient, low NOx</span></div>
    <div class="stat rv d3"><b>Up to 21,500 L</b><span>Large-volume storage tanks, glass-lined or stainless, solar coils available</span></div>
  </div>
  <div class="chips rv" style="margin-top:28px"><span>Hotels &amp; resorts</span><span>Hostels &amp; staff quarters</span><span>Spas &amp; wellness</span><span>Office buildings</span><span>Residential complexes</span><span>Hospitals &amp; nursing homes</span><span>Sports &amp; fitness centres</span><span>Industrial &amp; mining sites</span></div>
</div></section>
<section class="section" id="repair"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Emergency pipe repair</div><h2>Repair leaks in minutes. Avoid downtime for days.</h2><p class="lead">When a pipe leaks, cracks or corrodes, every minute of downtime costs money. Clamp-on repair couplings provide a fast, reliable, permanent repair, often paying for themselves in a single avoided shutdown.</p></div>
  <div class="table-scroll rv"><table class="compare">
    <thead><tr><th></th><th>Traditional repair</th><th>Coupling repair</th></tr></thead>
    <tbody>
      <tr><td>Pipe removal</td><td>Required</td><td>Not required</td></tr>
      <tr><td>Welding</td><td>Required</td><td>No welding</td></tr>
      <tr><td>Hot work permit</td><td>Required</td><td>Not required</td></tr>
      <tr><td>Shutdown</td><td>Long</td><td>Minimal or none</td></tr>
      <tr><td>Safety risk</td><td>High</td><td>Safe</td></tr>
      <tr><td>Time to repair</td><td>Hours to days</td><td>15 to 30 minutes</td></tr>
    </tbody>
  </table></div>
  <div class="steps rv" style="margin-top:60px"><div class="s"><h3>Spot the damage</h3><p>Leak, crack, corroded section or failed joint.</p></div><div class="s"><h3>Fit the coupling</h3><p>Position the coupling or clamp over the damage.</p></div><div class="s"><h3>Tighten &amp; resume</h3><p>Secure it and restore flow without hot work.</p></div></div>
  <h3 class="rv" style="margin:60px 0 20px">Product range</h3>
  <div class="trio">
    <div class="t rv"><img src="assets/img/coupling-repair.jpg" alt="Repair coupling" loading="lazy" style="background:#212a31;object-fit:contain"><div><h4>Repair coupling</h4><p>For repairing corrosion, cracks and leaking joints on steel, cast iron, PE and PVC pipes.</p></div></div>
    <div class="t rv d1"><img src="assets/img/coupling-clamp.jpg" alt="Repair clamp" loading="lazy" style="background:#212a31;object-fit:contain"><div><h4>Repair clamp</h4><p>Ideal for large damaged areas, pin-hole leaks and corroded sections up to 250 mm.</p></div></div>
    <div class="t rv d2"><img src="assets/img/coupling-flex.jpg" alt="Flex and open-flex coupling" loading="lazy" style="background:#212a31;object-fit:contain"><div><h4>Flex / open-flex coupling</h4><p>For pipe connections, modifications and retrofits. Installs without removing lines.</p></div></div>
  </div>
  <div class="split rv" style="margin-top:40px;gap:40px;align-items:start">
    <div><h4>Stocking range: DN50 to DN300</h4><p style="margin:0">Supplied by ISEPL for industrial, commercial and municipal clients. Share the pipe material, size (DN) and damage details for a quote.</p></div>
    <div><h4>Pipe material compatibility</h4><div class="chips"><span>Steel</span><span>Stainless steel</span><span>Galvanised iron</span><span>Ductile iron</span><span>Cast iron</span><span>HDPE</span><span>PVC</span></div></div>
  </div>
</div></section>
''',
    apps_title='Industrial, commercial and residential water.',
    apps_lead='We work with plant engineers, facility managers, consultants and developers on new projects and on upgrades to running facilities.',
    apps=['Chemical & process industries', 'Pharmaceuticals', 'Food & beverage', 'Power & utilities', 'Water & wastewater plants', 'Infrastructure', 'Hotels & hospitals', 'Commercial buildings', 'Residential communities', 'Villas'],
    regions='Southern states (Telangana, Andhra Pradesh, Karnataka, Tamil Nadu, Kerala) · Western states (Maharashtra, Gujarat)',
)

# ------------------------------------------------------------------ EARTH
EARTH = dict(
    key='earth',
    meta_title='Siphonic Roof Drainage, Drainage Channels & Rainwater Harvesting | ISEPL',
    meta_desc='Siphonic roof drainage, rainwater harvesting storage integration, surface drainage channels and special drainage products for industries in South and West India.',
    hero_img='assets/img/siphonic-roof.jpg', hero_pos='center',
    h1='From the roof to the water table.',
    lead='Collect fast. Convey efficiently. Then store, recharge or reuse. Siphonic roof drainage, linear drainage channels, PE manholes, underground storage and rainwater harvesting, engineered as one continuous system.',
    subnav=[('system', 'Integrated system'), ('siphonic', 'Siphonic drainage'), ('channels', 'Drainage channels'), ('storage', 'Storage & harvesting'), ('solutions', 'Solutions'), ('sites', 'By site'), ('applications', 'Applications')],
    body=f'''<section class="section" id="system"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Integrated underground drainage &amp; water management</div><h2>One continuous system, roof to ground.</h2>
  <p class="lead">Siphonic roof drainage, linear drainage channels, underground storage and rainwater harvesting, engineered together for commercial, industrial, institutional and residential projects.</p></div>
  <figure class="figure rv" style="margin:0"><img src="assets/img/drainage-system.jpg" alt="Schematic: siphonic roof outlets feed a downpipe into underground storage modules, with channel drains, recharge and pumped reuse" loading="lazy">
    <div class="legend">
      <span><b>1</b>Siphonic roof outlets and full-bore collector pipe</span>
      <span><b>2</b>Single downpipe into the underground network</span>
      <span><b>3</b>Linear drainage channel for surface run-off</span>
      <span><b>4</b>Underground pipework</span>
      <span><b>5</b>Modular storage: recharge, attenuation or harvesting</span>
      <span><b>6</b>Pump and reuse: irrigation, flushing, cooling make-up</span>
    </div></figure>
  <div class="stats" style="margin-top:40px">
    <div class="stat rv">{icon('roof', ' style="width:30px;height:30px;color:var(--earth);margin-bottom:12px"')}<b style="font-size:1.2rem">Fewer pipes</b><span>Siphonic roofs run full-bore and level, so fewer downpipes and no fall eating into ceiling voids.</span></div>
    <div class="stat rv d1">{icon('channel', ' style="width:30px;height:30px;color:var(--earth);margin-bottom:12px"')}<b style="font-size:1.2rem">Strong, fast to lay</b><span>Lightweight polymer concrete channels in 1 m units, in load classes A15 to E600.</span></div>
    <div class="stat rv d2">{icon('grid', ' style="width:30px;height:30px;color:var(--earth);margin-bottom:12px"')}<b style="font-size:1.2rem">High-void storage</b><span>Modular crates typically store over 95% of the excavated volume, even under traffic.</span></div>
    <div class="stat rv d3">{icon('water', ' style="width:30px;height:30px;color:var(--earth);margin-bottom:12px"')}<b style="font-size:1.2rem">Recharge &amp; reuse</b><span>Harvest for irrigation and flushing, or return water to the ground through recharge.</span></div>
  </div>
  <div class="table-scroll rv" style="margin-top:40px"><table class="spec navy"><thead><tr><th>Solution</th><th>What it does</th><th>Best for</th><th>Key data</th></tr></thead><tbody>
    <tr><td>Siphonic roof drainage</td><td>Drains large roofs through full-bore, level pipework with few downpipes</td><td>Airports, malls, warehouses, factories, stadiums</td><td>Cost-effective from roughly 1,000 m² of roof; designed to BS 8490 / BS EN 12056-3</td></tr>
    <tr><td>Linear drainage channels</td><td>Collects surface run-off from landscapes, ramps, yards and roads</td><td>Walkways, car parks, kerbsides, loading yards</td><td>EN 1433 classes A15 to E600; five sizes, 55 × 100 to 300 × 300 mm</td></tr>
    <tr><td>Underground storage and harvesting</td><td>Holds stormwater for recharge, attenuation or reuse</td><td>Podiums, car parks, campuses, industrial sites</td><td>50 to 5,000 m³ and beyond; void ratio above 95%; standard and heavy duty</td></tr>
  </tbody></table></div>
</div></section>

<section class="section" id="siphonic"><div class="wrap split">
  <div class="rv">
    <div class="eyebrow">Siphonic roof drainage</div>
    <h2>Smaller pipes. Level runs. No underground pipework.</h2>
    <p class="lead">In a conventional gravity system only about 30% of the pipe carries water. A primed siphonic system runs full bore, so pipes can be much smaller and run level at roof height, all the way to the storage tank or discharge point.</p>
    <ul class="ticks">
      <li>Fewer outlets and downpipes for large roofs</li>
      <li>Horizontal pipework with no gradient: easy coordination with other services</li>
      <li>No underground collection pipes, less excavation</li>
      <li>Anti-block outlets for concrete, metal gutter and membrane roofs, 4 to 90 L/s</li>
    </ul>
  </div>
  <div class="media rv d1"><img src="assets/img/siphonic-outlet.jpg" alt="Anti-block siphonic roof outlet" loading="lazy" style="background:#000;aspect-ratio:4/3.3;object-fit:contain"></div>
</div></section>

<section class="section tight soft" id="flow"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">How it works</div><h2>Four stages of siphonic flow.</h2><p class="lead">As rainfall intensifies, the system primes itself, moving from gravity flow to full-bore siphonic flow with maximum capacity.</p></div>
  <div class="flow">
    <div class="f rv"><div class="pipe"><i style="height:18%"></i></div><small>0 – 20% · Light rain</small><h4>Gravity flow</h4><p>Water flows along the pipe with air carried above it.</p></div>
    <div class="f rv d1"><div class="pipe"><i style="height:38%"></i></div><small>20 – 40% · Moderate rain</small><h4>Plug flow</h4><p>Air pockets are driven down the pipe by water plugs, keeping it self-cleaning.</p></div>
    <div class="f rv d2"><div class="pipe"><i style="height:68%"></i></div><small>40 – 70% · Heavy rain</small><h4>Bubble flow</h4><p>Water fills the pipe and carries air bubbles in suspension.</p></div>
    <div class="f rv d3"><div class="pipe"><i style="height:100%"></i></div><small>70 – 100% · Design storm</small><h4>Full-bore flow</h4><p>Air is purged and the pipe runs full, delivering far greater capacity.</p></div>
  </div>
  <div class="table-scroll rv" style="margin-top:50px"><table class="compare">
    <thead><tr><th></th><th>Gravity system</th><th>Siphonic system</th></tr></thead>
    <tbody>
      <tr><td>Pipe filled with water</td><td>About 30%</td><td>100% when primed</td></tr>
      <tr><td>Pipe size</td><td>Larger</td><td>Significantly smaller</td></tr>
      <tr><td>Pipe routing</td><td>Needs gradient, clashes with services</td><td>Runs level, easy coordination</td></tr>
      <tr><td>Underground pipework</td><td>Required</td><td>Not required</td></tr>
      <tr><td>Water depth at outlet</td><td>Deeper</td><td>Lower</td></tr>
      <tr><td>Below-ground works</td><td>Trenching across the whole footprint</td><td>One consolidated connection</td></tr>
      <tr><td>Rainwater reuse</td><td>Many scattered collection points</td><td>One high-level route into storage</td></tr>
    </tbody>
  </table></div>
  <figure class="figure rv" style="margin:40px 0 0"><img src="assets/img/siphonic-vs-gravity.jpg" alt="Gravity drainage with sloped part-full pipes and many downpipes, compared with siphonic drainage with level full-bore pipes and one downpipe" loading="lazy"><figcaption>Simplified schematic. Outlet quantities, pipe sizes and layout are calculated for each roof area and rainfall intensity. Roofs above roughly 1,000 to 1,500 m² gain most; the benefit grows beyond 5,000 m².</figcaption></figure>
</div></section>
''',
    sol_title='Drainage & harvesting solutions',
    sol_lead='From the roof to the tank to the ground: integrated systems that protect your facility from flooding and turn rainwater into a resource.',
    products=[
        dict(img='assets/img/siphonic-outlet.jpg', fit='contain', bg='#000', title='Siphonic roof drainage', desc='Complete design, supply and installation of siphonic systems for large and complex roofs.',
             points=['Anti-vortex outlets with built-in membrane clamping (EN 1253-2)', 'HDPE collector pipework rated for negative pressure', 'Rigid brackets and anchor clamps', 'Secondary overflow for storms beyond design']),
        dict(icon='channel', title='Linear drainage channels', desc='Polymer concrete channels to EN 1433, from pedestrian paths to port yards.',
             points=['Zero water absorption, frost and chemical resistant', 'Self-cleaning smooth bore', 'Light 1 m units: one-person handling', 'Load classes A15 to E600']),
        dict(icon='grid', title='Underground storage modules', desc='Interlocking modular geocellular crates beneath car parks, podiums and landscapes.',
             points=['Void ratio above 95%', 'Standard and heavy-duty modules', '50 to 5,000 m³ and beyond', '50 to 60 year design life, recyclable']),
        dict(icon='tank', title='Rainwater harvesting', desc='Roof catchment, first-flush diversion, filtration, storage, pump and treatment for reuse or recharge.',
             points=['Irrigation, flushing and cooling-tower make-up', 'Silt traps and filters at every inlet', 'Recharge pits for overflow']),
        dict(icon='house', title='PE manholes & inspection chambers', desc='Monolithic polyethylene manholes and chambers with high structural durability.',
             points=['Chemical resistant for industrial sites', 'Leak-tight, lightweight installation', 'Campus, roadway and podium networks']),
        dict(icon='roof', title='Special drainage products', desc='Stormwater management for special areas, including runoff containment and indoor drainage.',
             points=['Stormwater attenuation and flood management', 'Indoor stainless shower channels and point drains', 'Balcony drainage']),
    ],
    after=f'''<section class="section" id="channels"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Surface &amp; underground conveyance</div><h2>Linear drainage channels.</h2>
  <p class="lead">Cast from resin-bound mineral aggregates instead of cement, polymer concrete channels combine high compressive and flexural strength with low weight. The dense, non-porous body absorbs no water, resists frost and chemicals, and the smooth bore keeps flow fast and silt out.</p></div>
  <div class="table-scroll rv"><table class="spec"><thead><tr><th>Class · wheel load</th><th>Application environment</th><th>55×100</th><th>100×100</th><th>150×150</th><th>200×200</th><th>300×300</th></tr></thead><tbody>
    {''.join(f'<tr><td>{c}</td><td>{a}</td>' + ''.join('<td class="ok-c">✓</td>' if x else '<td class="na-c">–</td>' for x in m) + '</tr>' for c, a, m in [
      ('A15 · 15 kN', 'Pedestrian areas, gardens, parks, cycle paths, landscaped walkways', (1, 1, 1, 1, 1)),
      ('B125 · 125 kN', 'Footways, residential drives, private car parks, parking decks', (1, 1, 1, 1, 1)),
      ('C250 · 250 kN', 'Kerbside channels and road edges within 0.5 m of the carriageway', (1, 1, 1, 1, 1)),
      ('D400 · 400 kN', 'Carriageways, hard shoulders, commercial access roads, high-traffic parking', (0, 1, 1, 1, 1)),
      ('E600 · 600 kN', 'Loading bays, logistics hubs, ports, docks, airports, industrial yards', (0, 0, 0, 1, 1))])}
  </tbody></table></div>
  <p class="disclaimer">D400 and E600 channels come with galvanised steel top-edge reinforcement and heavy-duty ductile iron gratings. Where traffic conditions are uncertain, choose the higher class. Gratings: single slot, double slot, ductile slot and triangular slot. Standard unit length 1,000 mm.</p>
</div></section>

<section class="section soft" id="storage"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Underground storage &amp; rainwater harvesting</div><h2>Catch it. Filter it. Put it to work.</h2>
  <p class="lead">One underground platform, three strategies. Interlocking modular crates form a high-void structure beneath car parks, podiums and landscapes. How the structure is wrapped and connected decides its job.</p></div>
  <div class="trio">
    <div class="t rv"><img src="assets/img/storage-recharge.jpg" alt="Groundwater recharge with permeable wrap" loading="lazy"><div><h4>1 · Groundwater recharge</h4><p>A permeable geotextile wrap lets water percolate into the soil. Suits permeable ground and by-laws that require recharge structures.</p></div></div>
    <div class="t rv d1"><img src="assets/img/storage-attenuation.jpg" alt="Stormwater attenuation with impermeable wrap and controlled outlet" loading="lazy"><div><h4>2 · Stormwater attenuation</h4><p>An impermeable geomembrane makes a watertight tank; a controlled outlet releases flow at the rate the drain can accept.</p></div></div>
    <div class="t rv d2"><img src="assets/img/storage-harvesting.jpg" alt="Rainwater harvesting with pumped reuse" loading="lazy"><div><h4>3 · Rainwater harvesting</h4><p>Pre-filtered roof water is stored, then pumped to irrigation, flushing, cooling-tower make-up and washing.</p></div></div>
  </div>
  <div class="split" style="margin-top:50px;align-items:start;gap:40px">
    <div class="rv"><h3>Typical module specification</h3><div class="table-scroll"><table class="spec navy"><tbody>
      <tr><td>Module type</td><td>Modular geocellular polypropylene, standard and heavy duty</td></tr>
      <tr><td>Void ratio</td><td>Above 95% usable storage</td></tr>
      <tr><td>Capacity</td><td>Recharge pits up to 5,000 m³ and beyond</td></tr>
      <tr><td>Traffic duty</td><td>Heavy-duty modules for car parks and roads</td></tr>
      <tr><td>Design life</td><td>50 to 60 years, recyclable material</td></tr>
      <tr><td>Wrap</td><td>Geotextile (recharge) or geomembrane (attenuation, harvesting)</td></tr>
      <tr><td>Access</td><td>Inspection chambers; CCTV and jetting through the open cells</td></tr>
      <tr><td>Pre-filtration</td><td>Silt trap or filter at every inlet</td></tr>
    </tbody></table></div></div>
    <div class="rv d1"><h3>Sizing at a glance</h3>
      <div class="formula">V = A × R × C</div>
      <p style="font-size:.92rem">A = roof catchment (m²), R = design rainfall (m), C = runoff coefficient, typically 0.8 to 0.9 for roofs. Illustration: 5,000 m² × 0.10 m × 0.85 = 425 m³ per 100 mm event. Final volume also reflects daily demand and the permitted discharge rate.</p>
      <h4 style="margin-top:22px">Rainwater harvesting chain</h4>
      <div class="chips"><span>Roof catchment</span><span>First flush diverter</span><span>Filter</span><span>Underground storage</span><span>Pump &amp; treatment</span><span>Reuse</span></div>
      <p style="font-size:.86rem;color:var(--muted);margin-top:12px">Overflow beyond storage is routed to a recharge pit or the drain. Installed in eight steps, from survey and excavation to backfill and access.</p>
    </div>
  </div>
</div></section>

<section class="section" id="sites"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Application-wise solutions</div><h2>The right system for every site.</h2><p class="lead">Typical combinations of roof drainage, channels and underground storage.</p></div>
  <div class="panel on" style="grid-template-columns:repeat(4,1fr)">
    {''.join(f'<div class="app c-earth rv"><h4>{t}</h4><p>{d}</p></div>' for t, d in [
      ('Airports & terminals', 'Siphonic roofs · E600 / D400 apron channels · attenuation tank'),
      ('Malls & commercial centres', 'Siphonic roofs · B125 / C250 ramp channels · harvesting for flushing and cooling'),
      ('Warehouses & logistics', 'Siphonic roofs · E600 yard channels · attenuation before discharge'),
      ('Factories & industrial sites', 'Siphonic roofs · heavy-duty channels · harvesting for process water'),
      ('Residential communities', 'A15 / B125 channels · recharge pits · harvesting for gardens'),
      ('Hotels, campuses & offices', 'Landscape channels · harvesting for irrigation · recharge'),
      ('Roads & urban infrastructure', 'C250 / D400 channels · attenuation under verges and medians'),
      ('Podiums, basements & car parks', 'B125 channels · heavy-duty storage beneath the slab')])}
  </div>
  <div class="split rv" style="margin-top:56px;align-items:start;gap:40px">
    <div><h3>Indian regulatory &amp; standards context</h3>
      <ul class="ticks" style="font-size:.92rem">
        <li>NBC 2016, Part 9, Section 2 (Drainage and Sanitation): design of drains for rain and storm water, roof drainage pipe sizing, rainwater harvesting and groundwater recharge</li>
        <li>IS 15797:2008, roof-top rainwater harvesting guidelines: runoff coefficients, first flush, filtration, storage and recharge structures</li>
        <li>CGWA / CGWB guidelines and state and municipal by-laws on recharge and harvesting thresholds</li>
        <li>EN 1433, EN 1253, BS 8490 and BS EN 12056-3 product and design standards</li>
      </ul></div>
    <div><h3>How we deliver</h3>
      <div class="steps" style="grid-template-columns:repeat(5,1fr)">{''.join(f'<div class="s"><h4 style="font-size:.95rem">{x}</h4></div>' for x in ['Assess', 'Calculate', 'Supply', 'Install support', 'Commission'])}</div>
      <p style="font-size:.88rem;color:var(--muted);margin-top:18px">Local permissions, test documentation and authority acceptance are project-specific. ISEPL shares available documentation and advises on what your site needs. Send us the roof plan and site details for a sizing recommendation and layout.</p></div>
  </div>
</div></section>

<section class="section soft" style="padding-bottom:80px"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Proven worldwide</div><h2>Trusted on landmark roofs.</h2><p class="lead">Siphonic technology is the preferred choice for the world’s largest roofs: airports, stadiums, data centres, logistics hubs and factories.</p></div>
  <div class="prod-grid">
    <div class="prod rv"><div class="ph"><img src="assets/img/stadium-roof.jpg" alt="Stadium roof" loading="lazy"></div><div class="bd"><h3>Stadiums &amp; airports</h3><p style="margin:0">Huge catchment areas drained with minimal pipework.</p></div></div>
    <div class="prod rv d1"><div class="ph"><img src="assets/img/datacenter.jpg" alt="Data centre building" loading="lazy"></div><div class="bd"><h3>Data centres</h3><p style="margin:0">Level pipe runs that avoid clashes with critical services.</p></div></div>
    <div class="prod rv d2"><div class="ph"><img src="assets/img/office-building.jpg" alt="Commercial office building" loading="lazy"></div><div class="bd"><h3>Commercial &amp; industrial</h3><p style="margin:0">Factories, warehouses, malls and office campuses.</p></div></div>
  </div>
</div></section>
''',
    apps_title='Built for industries and large roofs.',
    apps_lead='Our drainage and harvesting solutions serve industrial and commercial facilities where roof areas are large and rainfall is intense.',
    apps=['Factories & manufacturing', 'Warehouses & logistics parks', 'Data centres', 'Airports & aircraft hangars', 'Stadiums & convention centres', 'Shopping malls', 'Office complexes', 'Industrial yards & loading bays'],
    regions='Southern states (Telangana, Andhra Pradesh, Karnataka, Tamil Nadu, Kerala) · Western states (Maharashtra, Gujarat)',
)


# ------------------------------------------------------------------ SKY
SKY = dict(
    key='sky',
    meta_title='Tubular Daylighting, Acoustics & Tensile Roofing | ISEPL',
    meta_desc='ISEPL Sky (Akasha): tubular daylighting systems, architectural and industrial acoustics, and tensile membrane roofing for industrial, infrastructure and residential projects.',
    hero_img=None,
    h1='The space overhead, engineered.',
    lead='The Sky vertical covers the overhead spatial and acoustic envelope: glare-free daylight brought deep indoors, sound brought under control, and lightweight membrane roofs that span column-free.',
    subnav=[('envelope', 'The envelope'), ('solutions', 'Solutions'), ('sectors', 'By sector'), ('applications', 'Applications')],
    body=f'''<section class="section" id="envelope"><div class="wrap split" style="align-items:start">
  <div class="rv">
    <div class="eyebrow">01 · Akasha · Overhead spatial &amp; acoustic envelope</div>
    <h2>Light, sound and shelter: the element above us.</h2>
  </div>
  <div class="rv d1">
    <p class="lead">Akasha, space, is the element that holds all the others. In a building it is the overhead envelope: how daylight enters, how sound behaves and how large spaces are sheltered.</p>
    <ul class="ticks">
      <li>Daylight without glare or heat gain, reducing daytime lighting load</li>
      <li>Speech clarity and lower noise in factories, auditoriums and clubhouses</li>
      <li>Weather-resistant, column-free cover for plazas, loading bays and parking</li>
    </ul>
  </div>
</div>
<div class="wrap" style="margin-top:50px">
  <div class="stats">
    <div class="stat rv">{icon('tube', ' style="width:32px;height:32px;color:var(--sky);margin-bottom:12px"')}<b style="font-size:1.2rem">Daylight deep indoors</b><span>Light pipes reach interior zones that windows cannot.</span></div>
    <div class="stat rv d1">{icon('acoustic', ' style="width:32px;height:32px;color:var(--sky);margin-bottom:12px"')}<b style="font-size:1.2rem">Echo under control</b><span>Absorption treats reverberation where people work and gather.</span></div>
    <div class="stat rv d2">{icon('tent', ' style="width:32px;height:32px;color:var(--sky);margin-bottom:12px"')}<b style="font-size:1.2rem">Column-free spans</b><span>Lightweight membranes for wide, open structures.</span></div>
    <div class="stat rv d3">{icon('leaf', ' style="width:32px;height:32px;color:var(--sky);margin-bottom:12px"')}<b style="font-size:1.2rem">Lower energy</b><span>Less artificial lighting and limited solar heat gain.</span></div>
  </div>
</div></section>
''',
    sol_title='Spatial & acoustic envelope solutions',
    sol_lead='Specialised products, sized and engineered for the space, from a villa core to a terminal concourse.',
    products=[
        dict(icon='tube', title='Tubular daylighting systems', desc='Light pipes channelling glare-free daylight deep indoors while limiting solar heat gain.',
             points=['High-bay daylighting for factories and warehouses', 'Concourse and corridor daylighting', 'Villa and core daylighting in homes']),
        dict(icon='acoustic', title='Architectural & industrial acoustics', desc='Baffles, ceiling clouds and absorption panels for echo and reverberation control.',
             points=['Factory acoustic baffles', 'Auditorium and clubhouse acoustics', 'Offices, studios and learning spaces']),
        dict(icon='tent', title='Tensile membrane roofing', desc='Lightweight, weather-resistant PVC/PTFE structures for column-free spans.',
             points=['Loading-bay and terrace canopies', 'Stadium and plaza roofs', 'EV parking canopies']),
    ],
    after=f'''<section class="section" id="sectors"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Sector-wise deployment</div><h2>Where the Sky vertical applies.</h2></div>
  <div class="panel on" style="grid-template-columns:repeat(3,1fr)">
    <div class="app c-sky rv"><span class="dot"><i></i>Industrial &amp; manufacturing</span><h4>High-bay daylight, quieter floors</h4><p>High-bay daylighting, factory acoustic baffles, loading-bay tensile canopies.</p></div>
    <div class="app c-sky rv d1"><span class="dot"><i></i>Infrastructure &amp; commercial</span><h4>Concourses, auditoriums, plazas</h4><p>Terminal concourse daylighting, auditorium acoustics, stadium and plaza roofs.</p></div>
    <div class="app c-sky rv d2"><span class="dot"><i></i>Residential &amp; townships</span><h4>Villas, clubhouses, terraces</h4><p>Villa and core daylighting, clubhouse acoustics, terrace and EV parking canopies.</p></div>
  </div>
  <div class="callout rv" style="border-left-color:var(--sky);background:#f4effb;margin-top:34px"><b>Also in development: solar for special applications.</b><p>We are evaluating solar products for specific site and process needs, to complement the Sky vertical. <a href="contact.html?interest=sky">Register your interest</a>.</p></div>
</div></section>
''',
    apps_title='Envelopes for spaces people use.',
    apps_lead='Industrial, infrastructure and residential projects where daylight, acoustics and open cover matter.',
    apps=['Factories & warehouses', 'Airport & metro concourses', 'Auditoriums', 'Stadiums & plazas', 'Clubhouses', 'Villas & apartments', 'Offices & studios', 'Schools & campuses', 'EV parking'],
    regions='Pan-India focus · project teams in South and West India',
    cta_title='Let’s design the space overhead.',
)
