---
layout: default
index1_categories:
  - commands
  - editor
  - excel
  - linux
  - make
  - shell
  - windows
links:
  - name: YS0
    url: https://github.com/YumaYX/YS0
  - name: YS1
    url: https://yumayx.github.io/YS1/
  - name: YS124
    url: https://yumayx.github.io/YS124/
  - name: YS910
    url: https://yumayx.github.io/YS910/
  - name: YS1XL
    url: https://github.com/YumaYX/YS1XL/
  - name: lllmd
    url: /lllmd/
playground:
  - name: Date
    url: /docs/date.html
---

{% assign sorted_categories = site.categories | sort %}

<section>
  <div class="row">
    <div class="one-half column">
      <h2>INDEX1</h2>
      <ul>
        {% for category in sorted_categories %}
          {% if page.index1_categories contains category[0] %}
          <li>
            <a href="{{ site.baseurl }}/{{ category[0] | slugify }}">
              {{ category[0] | upcase }}
            </a>
          </li>
          {% endif %}
        {% endfor %}
      </ul>

      <h2>INDEX2</h2>
      <ul>
        {% for category in sorted_categories %}
          {% unless page.index1_categories contains category[0] %}
          <li>
            <a href="{{ site.baseurl }}/{{ category[0] | slugify }}">
              {{ category[0] | upcase }}
            </a>
          </li>
          {% endunless %}
        {% endfor %}
      </ul>
      <ul>
        <li><a href="/docs/all/">All Posts</a></li>
      </ul>
    </div>

    <div class="one-half column">
      <h2>LINKS</h2>
      <ul>
        <li><a href="https://github.com/YumaYX?tab=repositories">GITHUB REPOSITORIES</a></li>
        {% for item in page.links %}
          <li><a href="{{ item.url }}">{{ item.name }}</a></li>
        {% endfor %}
      </ul>

      <h2>PLAYGROUND</h2>
      <ul>
        {% for item in page.playground %}
          <li><a href="{{ item.url }}">{{ item.name }}</a></li>
        {% endfor %}
      </ul>

      <h2>LATEST ARTICLES</h2>
      <ul>
        {% for post in site.posts limit:5 %}
          <li>
            <a href="{{ post.url | relative_url }}">
              #{{ forloop.index | prepend: '0' | slice: -2, 2 }} {{ post.title }}
            </a>
          </li>
        {% endfor %}
      </ul>
    </div>
  </div>
</section>
