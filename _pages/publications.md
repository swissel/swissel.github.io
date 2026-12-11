---
layout: single
title: Publications
permalink: /publications/
author_profile: true
---

{% comment %}
This page is built from _data/publications.yml, which is regenerated from
INSPIRE-HEP every week. Do not edit the list here; see README.md.
{% endcomment %}
{% assign pubs = site.data.publications %}

Refereed journal articles, newest first. Papers led by members of our group are
highlighted. The complete record, including conference proceedings, is on
[INSPIRE-HEP](https://inspirehep.net/authors/1050673) and
[ORCID](https://orcid.org/0000-0003-0569-6978).

{% if pubs.preprints and pubs.preprints.size > 0 %}
## Recent preprints
<ul class="wl-pubs">
{% for p in pubs.preprints %}{% include publication.html pub=p %}{% endfor %}
</ul>
{% endif %}

{% assign by_year = pubs.published | group_by: "year" | sort: "name" | reverse %}
{% for yr in by_year %}
## {{ yr.name }}
<ul class="wl-pubs">
{% for p in yr.items %}{% include publication.html pub=p %}{% endfor %}
</ul>
{% endfor %}
