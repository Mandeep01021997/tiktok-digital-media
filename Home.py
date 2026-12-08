import pandas as pd
import streamlit as st
from style import setup, html, section, chart, footer

setup("Home")

html("""
<div class="hero">
  <div>
    <h1>How TikTok Is Reshaping Digital Media</h1>
    <p class="lead">TikTok replaced “who you follow” with “what you watch.” This site looks at how that one change reshaped
    content discovery, creator careers and advertising, and what it tells us about where media goes next.</p>
    <div class="facts">
      <div><b>2B+</b><span>monthly users, Q1 2026</span></div>
      <div><b>200M+</b><span>US users</span></div>
      <div><b>150+</b><span>countries</span></div>
    </div>
  </div>
  <div class="phone"><div class="screen"><div class="feed">
    <div class="clip c1"><div class="tab">Following &nbsp; <b>For You</b></div>
      <div class="side"><div><i>♥</i>1.2M</div><div><i>💬</i>18K</div><div><i>↗</i>96K</div></div>
      <h5>@everyday.creator</h5><p>No followers yesterday. 3 million views today. #fyp</p></div>
    <div class="clip c2"><div class="tab">Following &nbsp; <b>For You</b></div>
      <div class="side"><div><i>♥</i>840K</div><div><i>💬</i>9K</div><div><i>↗</i>51K</div></div>
      <h5>@small.brand</h5><p>The algorithm found our customers before we did.</p></div>
    <div class="clip c3"><div class="tab">Following &nbsp; <b>For You</b></div>
      <div class="side"><div><i>♥</i>2.4M</div><div><i>💬</i>33K</div><div><i>↗</i>210K</div></div>
      <h5>@music.rewind</h5><p>A 1977 song, back in the charts because of one clip.</p></div>
  </div></div></div>
</div>
""")

section("Purpose of This Website",
        "Social media used to be built on friendships and follower counts. TikTok built it on attention signals instead. "
        "Understanding that shift helps explain today's news cycles, viral brands and the next wave of AI-curated media.")

section("Explore the Website")
html("""
<div class="rows">
  <div class="row"><h4><a href="/The_Algorithm" target="_self">The algorithm</a></h4><p>How the For You feed decides what each person sees, with an interactive simulator you can try.</p></div>
  <div class="row"><h4><a href="/Case_Study" target="_self">Case study</a></h4><p>The 2020 Ocean Spray “Dreams” video: one unplanned clip that moved a brand and a 43-year-old song.</p></div>
  <div class="row"><h4><a href="/Blog_Resources" target="_self">Blog &amp; resources</a></h4><p>Short posts on current trends and a curated list of trustworthy sources to keep reading.</p></div>
  <div class="row"><h4><a href="/About" target="_self">About</a></h4><p>Who made this site, its objectives, and how it connects to Modules 6–9.</p></div>
</div>
""")

section("TikTok's Global Growth, 2018–2026", "Monthly active users worldwide, in millions: from 55 million to over 2 billion in under eight years.")
growth = pd.DataFrame({
    "Period": ["Jan 2018", "Dec 2018", "Dec 2019", "Jul 2020", "Sep 2021", "Q1 2026"],
    "Users (M)": [55, 271, 508, 689, 1000, 2000],
})
chart(growth, "Period", "Users (M)", sort=None)
st.caption("Sources: ByteDance announcements, eMarketer, Sensor Tower. Figures rounded.")

footer()
