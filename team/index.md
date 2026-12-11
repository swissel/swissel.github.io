---
title: Team
nav:
  order: 3
  tooltip: Our group
redirect_from:
  - /people/
---

# {% include icon.html icon="fa-solid fa-users" %}Team

We're physicists, engineers, and students who like building things and taking them
to some of the coldest places on Earth, and now to the mountains of Argentina for
HERON. Click on anyone to learn more about them.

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

{% comment %} Add an "## Undergraduate Researchers" heading here when there are undergrads (role: undergrad). {% endcomment %}
{% include list.html data="members" component="portrait" filter="role == 'undergrad'" %}

{% include section.html %}

## Former group members

<ul class="alumni">
{% for a in site.data.alumni %}
  <li>{{ a.name }}{% if a.role %} ({{ a.role }}){% endif %}{% if a.next %} — <span class="alumni-next">{{ a.next }}</span>{% endif %}</li>
{% endfor %}
</ul>
