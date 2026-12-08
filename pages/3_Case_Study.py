import streamlit as st
from style import setup, html, page_hero, section, footer

setup("Case Study")
page_hero("Content page 2", "Case Study: Ocean Spray and the “Dreams” Viral Moment",
          "In 2020 an unplanned TikTok video helped a juice brand and a 1977 song go viral at the same time. No budget, no script.")

section("Background")
left, right = st.columns([1.5, 1], gap="large")
with left:
    html("""
    <p style="font-size:1.1rem;margin-top:0">In <b>September 2020</b>, Idaho warehouse worker <b>Nathan Apodaca</b> (@420doggface208)
    filmed himself skateboarding to work after his car broke down. He sipped <b>Ocean Spray</b> cranberry juice and lip-synced
    <b>Fleetwood Mac's “Dreams.”</b></p>
    <p>Within days the clip spread across TikTok and inspired thousands of remakes, including one by Fleetwood Mac's own
    Mick Fleetwood.</p>
    """)
with right:
    html("""
    <div class="panel feature">
      <h4>Key Facts</h4>
      <p>Platform: TikTok<br>Year: 2020<br>Brand: Ocean Spray<br>Song: “Dreams” (1977)<br>Ad spend: none</p>
    </div>
    """)

section("Timeline of Events", "How a commute video became a global marketing moment.")
html("""
<div class="steps" style="grid-template-columns:repeat(4,1fr)">
  <div class="step"><h4>The post</h4><p>The video lands on For You feeds.</p></div>
  <div class="step"><h4>The remixes</h4><p>Duets and remakes spread the trend.</p></div>
  <div class="step"><h4>The brand reply</h4><p>Ocean Spray gifts Apodaca a truck filled with juice.</p></div>
  <div class="step"><h4>The ripple</h4><p>“Dreams” returns to the charts, 43 years after release.</p></div>
</div>
""")

section("Analysis: Key Success Factors")
html("""
<div class="rows">
  <div class="row"><h4>Authenticity</h4><p>Unpolished, real-life content beat traditional advertising.</p></div>
  <div class="row"><h4>Interest-based discovery</h4><p>The creator wasn't famous. The algorithm surfaced him because people kept watching.</p></div>
  <div class="row"><h4>Participatory culture</h4><p>Remixes and duets turned one video into a movement.</p></div>
  <div class="row"><h4>Fast brand response</h4><p>Ocean Spray joined the conversation instead of trying to control it.</p></div>
  <div class="row"><h4>Cross-media impact</h4><p>A social video changed music charts and news coverage.</p></div>
</div>
""")

html("""<div class="quote">The lesson for brands: on TikTok, culture is made by viewers and creators.
The brands that win are the ones that listen and respond quickly.</div>""")

section("Lessons for Brands and Marketers")
html("""
<div class="grid3">
  <div class="panel"><h4>Listen first</h4><p>Social listening helps brands spot organic moments early.</p></div>
  <div class="panel"><h4>Be human</h4><p>Playful, quick, genuine replies outperform scripted PR.</p></div>
  <div class="panel"><h4>Back creators</h4><p>Creators, not brands, usually drive culture on TikTok.</p></div>
</div>
""")
footer()
