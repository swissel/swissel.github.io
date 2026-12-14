---
title: Team
nav:
  order: 3
  tooltip: Our group
redirect_from:
  - /people/
---

# {% include icon.html icon="fa-solid fa-users" %}Team

Learn more about the great group of people in the Wissel Lab.

{% comment %}
To show a group photo, upload it (e.g. assets/images/people/group.jpg) and
uncomment the figure below.
{% endcomment %}
{% comment %}
{% include figure.html image="assets/images/people/group.jpg" caption="The Wissel group at Penn State" %}
{% endcomment %}

{% include section.html %}

{% include list.html data="members" component="portrait" filter="role == 'principal-investigator'" %}

## Research Faculty

{% include list.html data="members" component="portrait" filter="role == 'research-faculty'" %}

## Postdoctoral Researchers

{% include list.html data="members" component="portrait" filter="role == 'postdoc'" %}

## Graduate Students

{% include list.html data="members" component="portrait" filter="role == 'phd'" %}

## Undergraduate Researchers

{% include list.html data="members" component="portrait" filter="role == 'undergrad'" %}

{% include section.html %}

## Former group members

{% assign groups = "postdoc|Postdoctoral researchers,phd|Graduate students,other|Undergraduate students" | split: "," %}
{% for g in groups %}
{% assign parts = g | split: "|" %}
{% assign people = site.data.alumni | where: "type", parts[0] %}
{% if people.size > 0 %}
### {{ parts[1] }}

<ul class="alumni">
{% for a in people %}
  <li>{% if a.url %}{% if a.url contains "://" %}{% assign href = a.url %}{% else %}{% assign href = a.url | relative_url %}{% endif %}<a href="{{ href }}">{{ a.name }}</a>{% else %}{{ a.name }}{% endif %}{% if a.years %} ({{ a.years }}){% endif %}{% if a.role %} ({{ a.role }}){% endif %}{% if a.next %} — <span class="alumni-next">{{ a.next }}</span>{% endif %}</li>
{% endfor %}
</ul>
{% endif %}
{% endfor %}
