---
layout: single
title: People
permalink: /people/
author_profile: false
classes: wide
---

{% comment %} Everything on this page comes from _data/people.yml {% endcomment %}
{% assign ppl = site.data.people %}

{% if ppl.group_photo.image %}
<figure class="wl-group-photo">
  <img src="{{ ppl.group_photo.image | relative_url }}" alt="{{ ppl.group_photo.caption | default: 'The Wissel group' }}">
  {% if ppl.group_photo.caption %}<figcaption>{{ ppl.group_photo.caption }}</figcaption>{% endif %}
</figure>
{% endif %}

## Principal Investigator

<div class="wl-people">
{% include person-card.html person=ppl.pi %}
</div>

{% for block in ppl.current %}
## {{ block.group }}

<div class="wl-people">
{% for p in block.members %}{% include person-card.html person=p %}{% endfor %}
</div>
{% endfor %}

## Former Group Members

<ul class="wl-alumni">
{% for a in ppl.alumni %}
  <li>{{ a.name }}{% if a.role %} ({{ a.role }}){% endif %}{% if a.next %} — <span class="wl-alumni__next">{{ a.next }}</span>{% endif %}</li>
{% endfor %}
</ul>

{% if site.author.email %}**Interested in joining?** Prospective graduate students and postdocs are welcome to
[get in touch](mailto:{{ site.author.email }}).{% endif %}
