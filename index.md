---
---

## Exploring the extreme universe through particle astrophysics

Cosmic neutrinos offer a unique window into the high-energy universe, informing both
our understanding of astrophysics and fundamental physics at the highest energy
scales. Our goal in the Wissel Lab is to discover the first neutrinos at ultra-high
energies, greater than 100 PeV.

With the discovery of astrophysical neutrinos and gravitational waves, we have entered
into a new era of multi-messenger astrophysics where combined observations from
high-energy neutrinos, gamma rays, cosmic rays, and, soon, gravitational waves can map
the complex dynamics of individual astrophysical objects. Flares, shocks, and other
non-thermal processes can accelerate subatomic particles to the highest energies ever
observed and neutrinos can be produced as the byproducts of hadronic acceleration.
These messenger neutrinos carry with them information about the dynamics of their
accelerator. We can also use these high-energy neutrinos to explore fundamental physics
interactions at energies inaccessible to accelerators here on Earth.

We use radio detection techniques to search for cosmic neutrinos, because they are
exceedingly rare events. Neutrinos and cosmic rays generate fast radio sparks when they
initiate showers in ice or air. Because air and ice are both radio transparent, the
particle showers can be detected from hundreds of kilometers away. Radio techniques
allow us to build neutrino telescopes with enormous detector volumes to balance the low
flux.

Want to know more? Take a look at our experiments below, from the ice sheets of
Greenland and Antarctica to the mountains of Argentina. If you'd like to be part of it, we'd love to
[hear from you]({{ "contact" | relative_url }}).

{%
  include figure.html
  image="assets/images/pueo-penguin.jpg"
  caption="An emperor penguin stops by while PUEO waits on its launch vehicle near McMurdo Station, Antarctica."
  width="100%"
%}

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
We're a group of research faculty, postdocs, and graduate students who build
instruments, spend summers on the ice (and soon in the mountains of Argentina), and
dig through the data looking for the rarest particles in the universe.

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
Curious about the details? Here are our papers, with the ones our group led at the
top.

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
