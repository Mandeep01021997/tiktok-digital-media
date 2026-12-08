import streamlit as st
from style import setup, html, page_hero, section, footer

setup("About")
page_hero("About", "About the Author and This Project",
          "A student project that uses one platform to explain a much bigger change in how media is made, found and paid for.")

left, right = st.columns([1, 1.6], gap="large")
with left:
    html("""
    <div class="panel feature">
      <h4>Mandeep Singh</h4>
      <p>Digital Media student<br>University of Niagara Falls Canada<br><br>
      <a href="mailto:Mandeep.Singh3844@myunfc.ca">Mandeep.Singh3844@myunfc.ca</a></p>
    </div>
    """)
with right:
    html("""
    <p style="font-size:1.1rem;margin-top:0">My Capstone Project examines how algorithm-driven platforms are reshaping media, marketing and culture.
    This website applies that topic, using TikTok as the main example. TikTok changed social media from <i>who you follow</i> to <i>what the algorithm thinks you will enjoy</i>.</p>
    <p>That change affects how news spreads, how brands advertise and how ordinary people build audiences.
    Each page explains one part of this shift in plain language, supported by real examples and credible sources.</p>
    """)

section("Project Objectives")
html("""
<div class="grid3">
  <div class="panel"><h4>Explain</h4><p>Show how TikTok's recommendation system curates content for each person.</p></div>
  <div class="panel"><h4>Show</h4><p>Use a real case study to show the platform's impact on brands and culture.</p></div>
  <div class="panel"><h4>Curate</h4><p>Collect trustworthy resources so readers can keep learning on their own.</p></div>
</div>
""")

section("Links to Course Modules 6–9", "Key course concepts applied throughout this website.")
html("""
<div>
  <span class="chip">Digital curation</span><span class="chip">Future of digital media</span>
  <span class="chip">Emerging technologies</span><span class="chip">AI recommendation systems</span>
  <span class="chip">Creator economy</span><span class="chip">Social commerce</span>
</div>
""")
footer()
