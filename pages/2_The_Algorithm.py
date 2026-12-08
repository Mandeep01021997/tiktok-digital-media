import pandas as pd
import streamlit as st
from style import setup, html, page_hero, section, chart, footer, CYAN

setup("The Algorithm")
page_hero("Content page 1", "How TikTok's Recommendation Algorithm Works",
          "How TikTok picks one video out of billions for one person, and why that changes who gets heard.")

html("""
<div class="quote">Older platforms showed you your friends. TikTok shows you whatever keeps you watching,
so a brand-new account with zero followers can reach millions.</div>
""")

section("Key Ranking Signals", "Based on TikTok's own public explanation of how it recommends videos.")
html("""
<div class="rows">
  <div class="row"><h4>How you interact</h4><p>Watch time, re-watches, likes, shares, comments, follows, and “Not interested” taps. These carry the most weight.</p></div>
  <div class="row"><h4>What the video contains</h4><p>Captions, hashtags, sounds and music, topics and effects used.</p></div>
  <div class="row"><h4>Your device and account</h4><p>Language, country setting and device type. These matter least.</p></div>
</div>
""")

section("The Content Distribution Cycle", "Every upload moves through the same five stages.")
html("""
<div class="steps">
  <div class="step"><h4>Upload</h4><p>A creator posts a clip.</p></div>
  <div class="step"><h4>Test pool</h4><p>A small group of viewers sees it first.</p></div>
  <div class="step"><h4>Measure</h4><p>Watch time and shares are scored.</p></div>
  <div class="step"><h4>Expand</h4><p>Strong clips move to larger pools.</p></div>
  <div class="step"><h4>Viral or stop</h4><p>Reach keeps growing, or fades out.</p></div>
</div>
""")

section("Interactive Demo: Engagement Score Simulator",
        "A teaching model only. TikTok's real system is far more complex and isn't public. Move the sliders to see what drives reach.")
c1, c2 = st.columns([1, 1], gap="large")
with c1:
    watch = st.slider("Average % of video watched", 0, 100, 60)
    shares = st.slider("Shares per 100 views", 0, 20, 3)
    comments = st.slider("Comments per 100 views", 0, 20, 2)
    likes = st.slider("Likes per 100 views", 0, 40, 8)
parts = {"Watch time": watch * 0.5, "Shares": shares * 2.0, "Comments": comments * 1.0, "Likes": likes * 0.5}
score = round(sum(parts.values()), 1)
with c2:
    verdict = ("Likely pushed to a much larger audience." if score >= 70
               else "Moderate. May get a second test pool." if score >= 45
               else "Distribution likely slows here.")
    html(f'<div class="panel feature"><p style="color:var(--muted);margin:0">Engagement score</p>'
         f'<h2 style="font-size:3rem;margin:.2rem 0">{score}</h2><p>{verdict}</p></div>')
    chart(pd.DataFrame({"Signal": list(parts), "Points": list(parts.values())}), "Signal", "Points",
          color=CYAN, sort=None, height=220)

section("Implications for Digital Media")
html("""
<div class="grid2">
  <div class="panel"><h4>Machines now curate</h4><p>Editors and follower counts matter less. Data signals decide what spreads.</p></div>
  <div class="panel"><h4>Filter bubbles</h4><p>Highly personal feeds raise real questions about echo chambers and screen time.</p></div>
  <div class="panel"><h4>AI at mass scale</h4><p>TikTok is the most visible example of AI recommendation shaping culture in real time.</p></div>
  <div class="panel"><h4>Regulation</h4><p>Data-security concerns led to the TikTok USDS Joint Venture in January 2026, a majority US-owned company that secures US data and the algorithm.</p></div>
</div>
""")
footer()
