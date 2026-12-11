---
title: Experiments
nav:
  order: 1
  tooltip: The instruments we build
---

# {% include icon.html icon="fa-solid fa-satellite-dish" %}Experiments

Our experiments span the globe, from the top of the Greenland ice sheet to the
skies over Antarctica, and soon to the mountains of Argentina. They all share one idea:
listen for faint radio pulses from particle showers, using as much ice, rock, or
air as we can watch at once. Here's what we're working on.

{% include section.html %}

{% for x in site.data.experiments %}
  {% include experiment.html experiment=x %}
{% endfor %}
