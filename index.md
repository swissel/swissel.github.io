---
---

# Wissel Lab

**Radio detection of the highest-energy neutrinos in the universe · Penn State**

Neutrinos are the ideal messengers of the extreme universe. Weakly interacting and
uncharged, they propagate undeterred and unabsorbed through the universe, pointing
straight back to the most powerful particle accelerators in nature. At the highest
energies, above 10 PeV, they are also exceedingly rare, so catching them requires
detectors far larger than anything we can build from scratch.

Our group uses radio techniques to turn natural targets into neutrino telescopes.
When a neutrino or cosmic ray starts a particle shower in ice or air, it emits a
nanosecond flash of radio waves. Because ice and air are transparent to radio, we can
watch enormous volumes of the Greenland and Antarctic ice sheets, and whole mountain
valleys, with sparse arrays of antennas on the ground, in the ice, and on balloons.

{% include section.html %}

## Experiments

<div class="experiments-compact">
{% for x in site.data.experiments %}
  {% include experiment.html experiment=x compact=true %}
{% endfor %}
</div>

{%
  include button.html
  link="experiments"
  text="More about our experiments"
  icon="fa-solid fa-arrow-right"
  flip=true
  style="bare"
%}

{% include section.html %}

## Latest news

{% assign recent = site.posts | slice: 0, 4 %}
{% for post in recent %}
  {% include post-excerpt.html lookup=post.slug %}
{% endfor %}

{%
  include button.html
  link="blog"
  text="All news"
  icon="fa-solid fa-arrow-right"
  flip=true
  style="bare"
%}

{% include section.html %}

{% capture text %}
Research faculty, postdocs, and graduate students working on RNO-G, HERON, PUEO,
IceCube-Gen2, and PBR.

{%
  include button.html
  link="team"
  text="Meet the team"
  icon="fa-solid fa-arrow-right"
  flip=true
  style="bare"
%}
{% endcapture %}

{%
  include feature.html
  image="assets/images/wais_pulser_install.jpg"
  link="team"
  title="Our Team"
  text=text
%}

{% capture text %}
Our papers, updated automatically from INSPIRE-HEP, with the ones led by our group
highlighted.

{%
  include button.html
  link="research"
  text="See our publications"
  icon="fa-solid fa-arrow-right"
  flip=true
  style="bare"
%}
{% endcapture %}

{%
  include feature.html
  image="assets/images/anita3_launch.jpg"
  link="research"
  title="Publications"
  flip=true
  text=text
%}
