---
layout: default
title: All Articles
permalink: /updates/
---

<section class="page-article">
  <div class="proun-joint">
    <svg class="proun-joint-svg" width="92" height="26" viewBox="0 0 92 26" aria-hidden="true">
      <line x1="0" y1="13" x2="92" y2="13" stroke="var(--ink)" stroke-width="1" />
      <polygon points="8,5 38,5 30,13 0,13" fill="var(--g2)" stroke="var(--ink)" stroke-width="0.7" />
      <rect x="30" y="9" width="22" height="8" fill="var(--ink)" />
      <rect x="52" y="5" width="8" height="8" fill="var(--red)" />
      <rect x="64" y="13" width="7" height="7" fill="var(--ochre)" />
    </svg>
    <div class="proun-joint-bar">
      <h1 class="proun-joint-title">All Articles &amp; Podcasts</h1>
      <span class="filter-count" style="font-family:var(--font-mono);font-size:11px;color:var(--g3);">{{ site.posts.size }} ENTRIES</span>
    </div>
  </div>

  {% assign current_year = "" %}
  {% for post in site.posts %}
    {% capture year %}{{ post.date | date: '%Y' }}{% endcapture %}
    {% if year != current_year %}
      {% if current_year != "" %}
        </div>
      {% endif %}
      {% assign current_year = year %}
      <h2 class="updates-year-header">
        <span class="tier-swatch" aria-hidden="true"></span>
        <span>{{ year }}</span>
      </h2>
      <div class="updates-ledger">
    {% endif %}

    <article class="ledger-row">
      <span class="ledger-date">{{ post.date | date: "%b %d" }}</span>
      <div>
        <h3 class="ledger-title"><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h3>
        {% if post.description and post.description != post.title %}
          <p class="ledger-excerpt">{{ post.description | strip_html | truncatewords: 36 }}</p>
        {% elsif post.excerpt %}
          <p class="ledger-excerpt">{{ post.excerpt | strip_html | truncatewords: 36 }}</p>
        {% endif %}
      </div>
    </article>

    {% if forloop.last %}
      </div>
    {% endif %}
  {% endfor %}
</section>
