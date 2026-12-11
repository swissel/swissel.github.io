---
layout: single
title: News
permalink: /news/
author_profile: true
---

{% comment %} Lists every file in _posts/, newest first. {% endcomment %}
<div class="wl-news">
{% for post in site.posts %}
  <article class="wl-news__item">
    <p class="wl-news__date">{{ post.date | date: "%B %-d, %Y" }}{% if post.tags.size > 0 %} · {{ post.tags | join: ", " }}{% endif %}</p>
    <h2 class="wl-news__title"><a href="{{ post.url | relative_url }}">{{ post.title }}</a></h2>
    <p>{{ post.excerpt | strip_html | truncatewords: 45 }}</p>
  </article>
{% endfor %}
</div>
