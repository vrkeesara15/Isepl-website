from icons import icon
from layout import head, header, footer, cta_band, wheel, ELEMENTS
import content as C

EL = {e[0]: e for e in ELEMENTS}


def trust_strip():
    return f'''<div class="trust rv d4">
  <div><b>{C.FOUNDER_YEARS}</b><span>Years of founder leadership</span></div>
  <div><b>{C.TEAM_SIZE}</b><span>Industry professionals</span></div>
  <div><b>{C.IIT_MENTORS}</b><span>{C.IIT_NAME} mentors</span></div>
  <div><b>5</b><span>Technical verticals</span></div>
</div>'''


def verticals():
    rows = ''
    for k, (num, theme, why, sectors, sols) in C.VERTICALS.items():
        _, name, skt, page, *_ = EL[k]
        cols = ''.join(f'<div class="v-sol"><h4>{t}</h4><p>{d}</p></div>' for t, d in sols)
        rows += f'''<article class="vertical c-{k} rv" id="v-{k}">
  <div class="v-head">
    <span class="v-ic bg-c">{icon(k)}</span>
    <div><small>{num} · {skt.upper()}</small><h3>{name}</h3></div>
  </div>
  <div class="v-theme"><h4>{theme}</h4><p>{why}</p><span class="v-sec">Target sectors: {sectors}</span></div>
  <div class="v-sols">{cols}</div>
  <a class="v-go" href="{page}" aria-label="Explore {name} solutions">Explore {name} {icon('arrow')}</a>
</article>
'''
    return rows


def page():
    h = head('ISEPL | Engineering the Five Elements for a Sustainable Future',
             'Integra Sustainable Enterprises (ISEPL), Hyderabad: specialised B2B engineering solutions across the five elements: Sky, Air, Fire, Water and Earth. Design, supply, erection and commissioning.')
    h += header('home')

    h += f'''<section class="hero"><div class="wrap">
  <div>
    <div class="el-dots rv">{''.join(f'<span class="c-{k}"><i></i>{EL[k][1]}</span>' for k in ('sky', 'air', 'fire', 'water', 'earth'))}</div>
    <h1 class="rv d1">Engineering the <span class="grad">five elements</span> for a sustainable future.</h1>
    <p class="lead rv d2">Specialised B2B engineering solutions across building infrastructure, industrial applications, environmental engineering and life-safety systems, structured around the Five Elements of Nature, the <em>Pancha Mahabhuta</em>.</p>
    <div class="btn-row rv d3">
      <a class="btn btn-primary" href="#concept">Explore the Five Elements {icon('arrow')}</a>
      <a class="btn btn-ghost" href="about.html">Meet the team</a>
    </div>
    {trust_strip()}
  </div>
  {wheel()}
</div></section>

<section class="scope" id="how"><div class="wrap">
  <div class="step rv"><span class="num">01</span><div><h4>Design</h4><p>Technical sizing, simulations, hydraulic calculations and hazard assessment.</p></div></div>
  <div class="step rv d1"><span class="num">02</span><div><h4>Supply</h4><p>OEM-backed products with test reports, approvals and submittals.</p></div></div>
  <div class="step rv d2"><span class="num">03</span><div><h4>Erection</h4><p>Installation by trained teams, coordinated with other trades on site.</p></div></div>
  <div class="step rv d3"><span class="num">04</span><div><h4>Commissioning</h4><p>Testing, performance verification, documentation and handover.</p></div></div>
</div></section>
'''

    # Concept
    elems = ''
    for i, k in enumerate(('sky', 'air', 'fire', 'water', 'earth')):
        _, name, skt, page, *_ = EL[k]
        why = C.VERTICALS[k][2]
        elems += f'<a class="cp-el c-{k} rv d{i % 4}" href="#v-{k}"><span class="bg-c">{icon(k)}</span><b>{name}</b><small>{skt}</small><p>{why}</p></a>'
    h += f'''<section class="section concept" id="concept"><div class="wrap">
  <div class="concept-grid">
    <div class="rv">
      <div class="eyebrow">The concept · Pancha Mahabhuta</div>
      <h2>Every building is an ecosystem of the five elements.</h2>
      <p class="lead">Ancient Indian thought describes all of nature through five elements: Akasha (sky), Vayu (air), Agni (fire), Jala (water) and Prithvi (earth). A modern building depends on the same five: the envelope overhead, the air inside, the fire risk it must control, the water it moves and heats, and the ground that carries its stormwater.</p>
      <p>ISEPL organises its entire portfolio around these elements. Each one is a specialised technical vertical, so clients get focused product engineering, not generalised contracting, with one accountable partner across all five.</p>
      <p class="motto">{C.MOTTO[0]} {C.MOTTO[1]} <em>{C.MOTTO[2]}</em></p>
    </div>
    <div class="cp-els">{elems}</div>
  </div>
</div></section>
'''

    # Five verticals with solutions
    h += f'''<section class="section soft" id="solutions"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Five elements · Our solutions</div><h2>Five specialised technical verticals.</h2>
  <p class="lead">Specialised product engineering, not generalised contracting. Here is what we deliver under each element.</p></div>
  <div class="verticals">{verticals()}</div>
</div></section>
'''

    # Sector deployment matrix as tabs
    tabs = panels = ''
    for i, (sector, row) in enumerate(C.MATRIX.items()):
        pid = 'p' + str(i)
        tabs += f'<button class="tab" role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="{pid}">{sector}</button>'
        cards = ''
        for k in ('sky', 'air', 'fire', 'water', 'earth'):
            _, name, skt, page, title, _s = EL[k]
            cards += f'<a class="app c-{k}" href="{page}"><span class="dot"><i></i>{name} · {skt}</span><h4>{title}</h4><p>{row[k]}</p></a>'
        panels += f'<div class="panel five{" on" if i == 0 else ""}" id="{pid}" role="tabpanel">{cards}</div>'
    h += f'''<section class="section" id="sectors"><div class="wrap" data-tabs>
  <div class="section-head center rv"><div class="eyebrow">Sector-wise deployment</div><h2>Five elements, applied to your sector.</h2>
  <p class="lead">Choose your sector to see how each element comes together on projects like yours.</p></div>
  <div class="tabs rv" role="tablist">{tabs}</div>
  <div class="rv d1">{panels}</div>
</div></section>
'''

    # People
    h += f'''<section class="section dark" id="people"><div class="wrap people">
  <div class="rv">
    <div class="eyebrow" style="color:#7fd48a">Our people</div>
    <h2>Founder-led. Professionally staffed. IIT-mentored.</h2>
    <p class="lead" style="color:#b6c3d6">ISEPL was founded by {C.FOUNDER}, who brings {C.FOUNDER_YEARS} years of leadership experience in national sales, business management, P&amp;L execution and market expansion. A team of {C.TEAM_SIZE} industry professionals delivers our projects, backed by {C.IIT_MENTORS} mentors from {C.IIT_NAME}.</p>
    <div class="btn-row"><a class="btn btn-primary" href="about.html#founder">About our founder {icon('arrow')}</a><a class="btn btn-ghost" href="about.html#team">Our team</a></div>
  </div>
  <div class="people-cards">
    <div class="pc rv">{icon('users')}<b>{C.TEAM_SIZE}</b><h3>Industry professionals</h3><p>Engineers and specialists covering design, supply, erection and commissioning across all five verticals.</p></div>
    <div class="pc rv d1">{icon('cert')}<b>{C.IIT_MENTORS}</b><h3>{C.IIT_NAME} mentors</h3><p>Backed by mentors from {C.IIT_NAME}, with ongoing engagement with IIT graduates and research scholars.</p></div>
    <div class="pc rv d2">{icon('chart')}<b>{C.FOUNDER_YEARS}</b><h3>Years of leadership</h3><p>Promoter experience in business management, national B2B sales, P&amp;L and market expansion.</p></div>
  </div>
</div></section>
'''

    # Featured: whole-home air (ISEPL's own offering)
    h += f'''<section class="section warm"><div class="wrap feature">
  <div class="media rv">
    <img src="assets/img/air-living-room.jpg" alt="Elegant living room with clean, fresh indoor air" loading="lazy">
    <div class="float"><div class="live">Typical indoor readings</div>
      <div class="row"><span>PM2.5</span><b>6 µg/m³</b></div>
      <div class="row"><span>CO₂</span><b>640 ppm</b></div>
      <div class="row"><span>Pressure</span><b>Positive</b></div>
    </div>
  </div>
  <div class="rv d1">
    <div class="eyebrow" style="--accent:var(--air)">Featured · Air · Vayu</div>
    <h2><span class="brandline">ONEAIR LIVING</span><br>Breathe better. Live quieter.</h2>
    <p class="lead">Our whole-home fresh air system treats the entire indoor airspace as one body of air. Positive-pressure, medical-grade filtered fresh air blocks outdoor pollution and continuously refreshes the air inside.</p>
    <div class="metrics">
      <div class="metric"><b>&lt;10</b><span>PM2.5 in single digits (µg/m³)</span></div>
      <div class="metric"><b>&lt;1000</b><span>CO₂ ppm, below the Pettenkofer limit</span></div>
      <div class="metric"><b>24/7</b><span>Clean air in every corner, every room</span></div>
    </div>
    <a class="btn btn-primary" style="--accent:var(--air)" href="air.html">Discover whole-home clean air {icon('arrow')}</a>
  </div>
</div></section>
'''

    # How we deliver
    pil = ''.join(f'<div class="card rv d{i}"><span class="pn">0{i + 1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(C.PILLARS))
    h += f'''<section class="section soft" id="deliver"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">How we deliver</div><h2>Four operational pillars.</h2>
  <p class="lead">We bridge the gap between advanced OEM technologies and effective project execution, with a coordinated approach to product selection, engineering, supply, installation and commissioning.</p></div>
  <div class="pillars">{pil}</div>
</div></section>
'''

    # Regions
    reg = [
        ('air', 'Air', 'Hyderabad, Bengaluru, Chennai, Pune and Mumbai: premium villas, hospitals, hotels and VIP residences.'),
        ('fire', 'Fire', 'Southern states, Maharashtra and Gujarat: industrial and commercial facilities.'),
        ('water', 'Water', 'Southern and western states: industrial, commercial and residential projects.'),
        ('earth', 'Earth', 'Southern and western states: industries, warehouses and large-roof facilities.'),
        ('sky', 'Sky', 'Pan-India: industrial, infrastructure and residential projects.'),
    ]
    rows = ''.join(f'<div class="region c-{k} rv d{i % 4}"><b><i></i>{n}</b><span>{t}</span></div>' for i, (k, n, t) in enumerate(reg))
    h += f'''<section class="section" id="regions"><div class="wrap regions">
  <div class="rv"><div class="eyebrow">Where we work</div><h2>Headquartered in Hyderabad. A pan-India focus.</h2>
  <p class="lead">With a pan-India business development focus and expert leadership support across key regions, our project teams currently serve clients across South and West India.</p>
  <a class="btn btn-outline" href="contact.html" style="margin-top:12px">Discuss your location {icon('arrow')}</a></div>
  <div class="region-list">{rows}</div>
</div></section>
'''
    h += cta_band()
    h += footer()
    return h
