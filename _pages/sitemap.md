---
layout: archive
title: Sitemap
permalink: /sitemap/
---
<nav class="site-index" aria-label="Sitemap">
  <h2>Pages</h2>
  <ul>
    {% for item in site.pages %}
      {% if item.title and item.sitemap != false %}
        <li><a href="{{ item.url | relative_url }}">{{ item.title | escape }}</a></li>
      {% endif %}
    {% endfor %}
  </ul>
  {% for collection in site.collections %}
    {% if collection.output and collection.docs.size > 0 %}
      <h2>{{ collection.label | replace: 'portfolio', 'Writing & outreach' | capitalize | escape }}</h2>
      <ul>
        {% for item in collection.docs reversed %}
          <li><a href="{{ item.url | relative_url }}">{{ item.title | escape }}</a></li>
        {% endfor %}
      </ul>
    {% endif %}
  {% endfor %}
</nav>
<a href="{{ '/sitemap.xml' | relative_url }}">XML sitemap</a>
