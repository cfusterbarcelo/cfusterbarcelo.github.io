---
layout: archive
title: Curriculum vitae
permalink: /cv/
excerpt: "Caterina Fuster-Barceló’s research appointments, education, awards, supervision and academic service. Download a short or full academic CV."
redirect_from:
  - /resume
---

<div class="cv-intro">
  <div>
    <h2>Dr. Caterina Fuster-Barceló</h2>
    <p>Postdoctoral researcher in computational bioimage analysis<br>Uhlmann Lab, University of Zurich</p>
  </div>
  <div class="downloads">
    <a download href="{{ '/files/Caterina-Fuster-Barcelo-CV-short.pdf' | relative_url }}">Short CV <span>PDF ↓</span></a>
    <a download href="{{ '/files/Caterina-Fuster-Barcelo-CV-full.pdf' | relative_url }}">Full CV <span>PDF ↓</span></a>
  </div>
</div>
<div class="cv-columns">
  <div>
    <section>
      <h2>Research appointments</h2>
      <dl>
        <dt>2025–present</dt><dd><strong>Postdoctoral researcher</strong>University of Zurich, Switzerland</dd>
        <dt>2023–2025</dt><dd><strong>Postdoctoral researcher</strong>Universidad Carlos III de Madrid &amp; IISGM, Spain</dd>
        <dt>2023</dt><dd><strong>Visiting researcher</strong>KTH &amp; SciLifeLab, Stockholm, Sweden</dd>
      </dl>
    </section>
    <section>
      <h2>Education</h2>
      <dl>
        <dt>2022</dt><dd><strong>PhD in Computer Science and Technology</strong>Universidad Carlos III de Madrid · <em>cum laude</em></dd>
        <dt>2020</dt><dd><strong>MSc in Cybersecurity</strong>Universidad Carlos III de Madrid</dd>
        <dt>2019</dt><dd><strong>BSc in Telematics Engineering</strong>Universitat de les Illes Balears</dd>
      </dl>
    </section>
  </div>
  <div>
    <section>
      <h2>Selected recognition</h2>
      <dl>
        <dt>2026</dt><dd>Selected to represent the University of Zurich at the <a href="{{ '/events/2027-gyss-singapore' | relative_url }}">2027 Global Young Scientists Summit</a>.</dd>
        <dt>2025</dt><dd>MSCA Postdoctoral Fellowship Seal of Excellence, European Commission.</dd>
        <dt>2023</dt><dd>UC3M Mobility Grant for a research stay at KTH and SciLifeLab.</dd>
      </dl>
    </section>
    <section>
      <h2>Leadership &amp; supervision</h2>
      <p>I led a <a href="{{ '/events/2024-globias-gothenburg' | relative_url }}">GloBIAS reproducibility study group</a> and co-organised <a href="{{ '/events/2024-ai4life-madrid' | relative_url }}">the AI4Life meeting in Madrid</a>. At UC3M I mentored undergraduate researchers and co-supervised a bachelor’s thesis on inner ear imaging.</p>
      <nav class="links" aria-label="Academic activities">
        {% for link in site.data.navigation.community limit:3 %}
          <a href="{{ link.url | relative_url }}">{{ link.title | escape }}</a>
        {% endfor %}
      </nav>
    </section>
  </div>
</div>
<div class="cv-more">
  <a class="arrow" href="{{ '/cv/full/' | relative_url }}">Browse the full CV</a>
  <p>All appointments, publications, teaching, academic service, training and earlier experience.</p>
</div>
