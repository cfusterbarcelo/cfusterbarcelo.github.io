---
layout: default
permalink: /
title: "Dr. Caterina Fuster-Barceló"
excerpt: "Postdoctoral researcher at the University of Zurich studying how AI models for microscopy transfer across datasets and laboratories."
redirect_from:
  - /about/
  - /about.html
---

<section class="bio">
  <div class="portrait">
    <picture><img src="{{ '/images/' | append: site.author.avatar | relative_url }}" alt="Caterina Fuster-Barceló at her desk" width="1040" height="1040" fetchpriority="high"></picture>
    <svg viewBox="0 0 360 360" fill="none" aria-hidden="true">
      <path d="M47 64A176 176 0 0 1 257 22" stroke="var(--steel)" stroke-width="2"/>
      <path d="M323 282A176 176 0 0 1 106 340" stroke="var(--accent)" stroke-width="3"/>
      <circle cx="269" cy="29" r="6" fill="var(--accent)"/>
      <circle cx="90" cy="331" r="4" fill="var(--slate)"/>
    </svg>
  </div>
  <div class="intro">
    <h1>Caterina Fuster-Barceló</h1>
    <p class="position">Postdoctoral researcher <span>·</span> University of Zurich</p>
    <p>I develop <strong>AI for microscopy</strong> in the <a href="https://www.mls.uzh.ch/en/research/uhlmann.html">Uhlmann&nbsp;Lab</a>. I study how well vision foundation models transfer across microscopes and what it takes to adapt them to new datasets.</p>
    <p>I also build <a href="{{ '/software/' | relative_url }}">open-source tools</a> for bioimage analysis and <a href="{{ '/teaching/' | relative_url }}">teach researchers</a> how to test and reuse models in their own experiments.</p>
    <nav class="profiles" aria-label="Contact and profiles">
      <a href="mailto:{{ site.author.email }}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="2" y="4.5" width="20" height="15" rx="2.5"/><path d="m3 6 9 7 9-7"/></svg>Email</a>
      <a href="{{ site.author.googlescholar | escape }}"><i class="ai ai-google-scholar" aria-hidden="true"></i>Google Scholar</a>
      <a href="https://github.com/{{ site.author.github }}"><i class="brand-icon" aria-hidden="true">&#xf09b;</i>GitHub</a>
      <a href="{{ site.author.orcid }}"><i class="ai ai-orcid" aria-hidden="true"></i>ORCID</a>
      <a href="https://www.linkedin.com/in/{{ site.author.linkedin }}"><i class="brand-icon" aria-hidden="true">&#xf08c;</i>LinkedIn</a>
    </nav>
  </div>
</section>
<section class="home-section">
  <div class="section-head">
    <h2>Research highlights</h2>
    <a class="arrow" href="{{ '/publications/' | relative_url }}">All publications</a>
  </div>
  <div class="features">
    {% for item in site.data.selected_outputs %}
      <article>
        <a href="{{ item.url | relative_url }}">
          <div class="figure"><img src="{{ '/images/research/' | append: item.image | relative_url }}" alt="{{ item.alt }}" class="{{ item.image | split: '.' | first }}"></div>
          <h3>{{ item.title }}</h3>
        </a>
        <p>{{ item.description }}</p>
      </article>
    {% endfor %}
  </div>
</section>
<section class="home-section">
  <div class="section-head">
    <h2>Talks &amp; teaching</h2>
    <a class="arrow" href="{{ '/talks/' | relative_url }}">All talks</a>
  </div>
  {% assign recent = site.talks | concat: site.teaching | sort: 'date' | reverse %}
  {% for post in recent limit:4 %}
    {% include activity.html item=post %}
  {% endfor %}
  <a class="arrow" href="{{ '/teaching/' | relative_url }}">Teaching &amp; mentoring</a>
</section>
