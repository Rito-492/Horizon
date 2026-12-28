---
layout: default
title: Horizon Daily
---

<div id="lang-zh" class="lang-section" lang="zh">
  <nav aria-label="简报资源">
    <a href="{{ '/feed-zh.xml' | relative_url }}">RSS 订阅</a> ·
    <a href="{{ '/subscriptions' | relative_url }}">订阅源</a> ·
    <a href="{{ '/public-api' | relative_url }}">数据 API</a>
  </nav>
  <h2>近期早晚报</h2>
</div>
<div id="lang-en" class="lang-section hidden" lang="en">
  <nav aria-label="Digest resources">
    <a href="{{ '/feed-zh.xml' | relative_url }}">RSS</a> ·
    <a href="{{ '/subscriptions' | relative_url }}">Sources</a> ·
    <a href="{{ '/public-api' | relative_url }}">Data API</a>
  </nav>
  <h2>Recent digests in Chinese</h2>
</div>

{% assign issues = site.posts | where: "lang", "zh" %}
<ul class="issue-list">
{% for post in issues limit:20 %}
  {% assign day = post.date | date: "%Y-%m-%d" %}
  {% if day != previous_day %}
    {% unless forloop.first %}</li>{% endunless %}
    <li><time datetime="{{ day }}">{{ day }}</time>
  {% endif %}
  <a href="{{ post.url | relative_url }}">{{ post.edition_label | default: "日报" | strip | escape }}</a>
  {% assign previous_day = day %}
  {% if forloop.last %}</li>{% endif %}
{% else %}
  <li>暂无简报 · No digests yet</li>
{% endfor %}
</ul>

<details>
  <summary>使用文档 · Guides</summary>
  <ul>
    <li><a href="{{ '/configuration' | relative_url }}">配置指南 · Configuration</a></li>
    <li><a href="{{ '/scrapers' | relative_url }}">信息源采集 · Scrapers</a></li>
    <li><a href="{{ '/scoring' | relative_url }}">选稿与评级 · Edition selection</a></li>
    <li><a href="https://github.com/Rito-492/Horizon">GitHub</a></li>
  </ul>
</details>
