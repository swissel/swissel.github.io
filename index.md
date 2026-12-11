---
---

## Listening for the universe's most energetic particles

Somewhere out there, nature is accelerating particles to energies millions of times
beyond anything we can reach on Earth, and we still don't know where or how.
Neutrinos might tell us. Weakly interacting and uncharged, they propagate undeterred
and unabsorbed through the universe, so they point straight back to where they came
from. The catch: at the highest energies they are incredibly rare. To catch even a
handful, you need a detector the size of a mountain range or an ice sheet.

So that's what we use. When a neutrino smashes into ice or rock, it makes a brief
flash of radio waves, and radio travels a long way through ice and air. That lets us
listen to huge natural volumes with antennas buried in the Greenland ice sheet,
perched on mountaintops, and flown on balloons high above Antarctica.

Want to know more? Take a look at our experiments below, read the latest news from
the field, or [get in touch]({{ "contact" | relative_url }}) if you'd like to join us.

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
instruments, spend summers on the ice, and dig through the data looking for the
rarest particles in the universe.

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
