from icons import icon
from layout import head, header, footer, cta_band, ELEMENTS, ADDRESS_HTML, EMAIL, PHONE, PHONE_TEL
import content as C

EL = {e[0]: e for e in ELEMENTS}


def page():
    h = head('About ISEPL | Founder, Team & Philosophy',
             f'About Integra Sustainable Enterprises (ISEPL), Hyderabad: founded by {C.FOUNDER}, a team of {C.TEAM_SIZE} industry professionals backed by {C.IIT_MENTORS} {C.IIT_NAME} mentors, engineering the five elements.')
    h += header('about')
    h += f'''<section class="page-hero" style="background:linear-gradient(160deg,#0b1c36,#17346a)">
  <div class="wrap">
    <div class="crumbs rv"><a href="index.html">Home</a> / About</div>
    <div class="eyebrow rv" style="color:#7fd48a">01 · About ISEPL</div>
    <h1 class="rv d1">A specialised engineering partner for India’s built environment.</h1>
    <p class="lead rv d2">Founder-led, staffed by {C.TEAM_SIZE} industry professionals and backed by {C.IIT_MENTORS} mentors from {C.IIT_NAME}. Engineering the five elements for a sustainable future.</p>
  </div>
</section>
<nav class="subnav" aria-label="On this page"><div class="wrap">
  <a href="#company">Company</a><a href="#founder">Founder</a><a href="#team">Team &amp; mentors</a><a href="#philosophy">Philosophy</a><a href="#partner">Partner with us</a><a href="#particulars">Corporate particulars</a>
</div></nav>

<section class="section" id="company"><div class="wrap split" style="align-items:start">
  <div class="rv">
    <div class="eyebrow">Who we are</div>
    <h2>Technology-driven solutions, structured around the five elements.</h2>
  </div>
  <div class="rv d1">
    <p class="lead">Integra Sustainable Enterprises Private Limited (ISEPL) is a specialised B2B engineering solutions company headquartered in Hyderabad, Telangana. Incorporated under the Companies Act, 2013, ISEPL delivers technology-driven solutions across building infrastructure, industrial applications, environmental engineering and life-safety systems.</p>
    <p>Our business portfolio is structured around the Five Elements of Nature (Pancha Mahabhuta): Sky, Air, Fire, Water and Earth. They represent our commitment to sustainable development, resource conservation and safer built environments.</p>
    <p>Through our four-stage delivery approach of Design, Supply, Erection and Commissioning, we work with specialised OEMs and technology providers to deliver application-specific engineering solutions across industrial, infrastructure, commercial and residential sectors.</p>
    <div class="vm">
      <div><small>VISION</small><p>{C.VISION}</p></div>
      <div><small>MISSION</small><p>{C.MISSION}</p></div>
    </div>
  </div>
</div>
<div class="wrap" style="margin-top:70px">
  <div class="eyebrow rv">Our strength</div>
  <div class="strength">
    <div class="rv"><b>{C.FOUNDER_YEARS}<small>years</small></b><h4>Leadership pedigree</h4><p>Promoter’s experience in business management, national B2B sales, P&amp;L and market expansion.</p></div>
    <div class="rv d1"><b>{C.TEAM_SIZE}<small>professionals</small></b><h4>Industry team</h4><p>A core team of industry professionals across design, execution and support.</p></div>
    <div class="rv d2"><b>{C.IIT_MENTORS}<small>mentors</small></b><h4>{C.IIT_NAME} backing</h4><p>Mentorship from {C.IIT_NAME} and engagement with IIT graduates and research scholars.</p></div>
    <div class="rv d3"><b>5<small>verticals</small></b><h4>Elemental portfolio</h4><p>Sky, Air, Fire, Water and Earth, delivered in four phases.</p></div>
  </div>
</div></section>

<section class="section soft" id="founder"><div class="wrap founder">
  <div class="portrait rv" role="img" aria-label="Portrait of {C.FOUNDER} (photo to be added)"><span>RK</span><small>Photo coming soon</small></div>
  <div class="rv d1">
    <span class="role">02 · {C.FOUNDER_ROLE}</span>
    <h2>{C.FOUNDER}</h2>
    <p class="lead">Founded by {C.FOUNDER}, ISEPL is driven by over {C.FOUNDER_YEARS.rstrip('+')} years of leadership experience in national sales, business management, P&amp;L execution, market expansion and business development.</p>
    <p>The company was established to address the growing demand for specialised engineering and sustainability solutions across India’s built-environment sector. Under this leadership, ISEPL aims to <b>bridge the gap between advanced OEM technologies and effective project execution</b>, giving customers a coordinated approach to product selection, engineering, supply, installation and commissioning.</p>
    <p>With a <b>pan-India business development focus</b> and expert leadership support across key regions, ISEPL is committed to building strong customer relationships, expanding its technology partnerships and delivering reliable engineering solutions.</p>
    <blockquote>“{C.MOTTO[0]} {C.MOTTO[1]} {C.MOTTO[2]}” Our operating philosophy, applied to every element we engineer.</blockquote>
  </div>
</div></section>

<section class="section" id="team"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Team &amp; mentors</div><h2>Experienced people behind every element.</h2>
  <p class="lead">Each vertical is backed by specialists who understand both the technology and the site. Together with our mentors, they turn OEM products into engineered, working systems.</p></div>
  <div class="team-grid">
    <div class="team-card rv"><b>{C.TEAM_SIZE}</b><h3>Industry professionals</h3><p>A {C.TEAM_SIZE}-member team of industry professionals covering technical sizing and design, OEM coordination and supply, site erection, and testing and commissioning.</p>
      <div class="team-els">{''.join(f'<span class="c-{k}">{EL[k][1]}</span>' for k in ('sky', 'air', 'fire', 'water', 'earth'))}</div></div>
    <div class="team-card rv d1"><b>{C.IIT_MENTORS}</b><h3>{C.IIT_NAME} mentors</h3><p>ISEPL is backed by {C.IIT_MENTORS} mentors from {C.IIT_NAME}, and engages with IIT graduates and research scholars to support the adoption of innovative engineering solutions.</p></div>
    <div class="team-card rv d2"><b>1</b><h3>Point of contact</h3><p>One accountable team across five complementary building systems, from the first site study to final handover, for developers, EPC contractors and facility owners.</p></div>
  </div>
</div></section>
'''
    phil = ''.join(f'<div class="card rv d{i}"><span class="pn">0{i + 1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(C.PHILOSOPHY))
    h += f'''<section class="section soft" id="philosophy"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Operating philosophy</div><h2>{C.MOTTO[0]} {C.MOTTO[1]} <span style="color:var(--brand-green)">{C.MOTTO[2]}</span></h2></div>
  <div class="pillars">{phil}</div>
</div></section>
'''
    stake = ''.join(f'<div class="rv d{i}"><small>FOR</small><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in pts)}</ul></div>' for i, (t, pts) in enumerate(C.STAKEHOLDERS))
    h += f'''<section class="section" id="partner"><div class="wrap">
  <div class="section-head rv"><div class="eyebrow">Partner with ISEPL</div><h2>Value for every stakeholder.</h2></div>
  <div class="stake">{stake}</div>
</div></section>
'''
    rows = ''.join(f'<tr><th scope="row">{k}</th><td>{"<code>" + v.split(" ")[0] + "</code> " + " ".join(v.split(" ")[1:]) if k.startswith(("Corporate", "GSTIN")) else v}</td></tr>' for k, v in C.PARTICULARS)
    rows += f'<tr><th scope="row">Registered &amp; corporate office</th><td>{ADDRESS_HTML}</td></tr>'
    rows += f'<tr><th scope="row">Official correspondence</th><td><a href="mailto:{EMAIL}">{EMAIL}</a> · Direct / WhatsApp <a href="tel:{PHONE_TEL}">{PHONE}</a></td></tr>'
    h += f'''<section class="section soft" id="particulars"><div class="wrap" style="max-width:960px">
  <div class="section-head rv"><div class="eyebrow">Corporate &amp; statutory particulars</div><h2>Company details.</h2></div>
  <div class="table-scroll rv"><table class="compare particulars"><thead><tr><th>Particular</th><th>Details</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
'''
    h += cta_band('Let’s build, protect and sustain together.')
    h += footer()
    return h
