import streamlit as st
from style import setup, html, page_hero, section, footer

setup("Blog & Resources")
page_hero("Blog & resources", "Blog and Curated Resources",
          "Short posts on what's changing now, plus hand-picked sources on TikTok, algorithms and digital media.")

section("Latest Blog Posts")
with st.expander("TikTok Shop and the rise of social commerce", expanded=True):
    st.write("TikTok is no longer only an entertainment app. Shopping is built into videos and livestreams, so discovery "
             "and purchase happen in the same place. That blurs the line between content and advertising, a key idea "
             "in the future of digital media.")
with st.expander("A new US ownership structure"):
    st.write("In January 2026 TikTok set up the TikTok USDS Joint Venture, a majority American-owned company, to keep "
             "operating in the US. ByteDance kept a 19.9% stake, with Oracle, Silver Lake and MGX as managing investors. "
             "It shows how data security and geopolitics now shape media platforms.")
with st.expander("Search is moving to video"):
    st.write("Many younger users now search TikTok for recipes, travel and product reviews. Brands need content that "
             "answers questions, not only content that entertains.")

resources = [
    ("How TikTok recommends videos #ForYou", "TikTok Newsroom", "Algorithm",
     "https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you",
     "TikTok's own explanation of the signals behind the For You feed."),
    ("TikTok Creative Center", "TikTok for Business", "Tools",
     "https://ads.tiktok.com/business/creativecenter", "Live trending hashtags, songs and top-performing ads."),
    ("TikTok for Business", "TikTok", "Tools", "https://www.tiktok.com/business",
     "Official hub for advertisers and brand accounts."),
    ("TikTok Transparency Center", "TikTok", "Policy", "https://www.tiktok.com/transparency",
     "Reports on content moderation, data and safety."),
    ("What you should know about the US TikTok deal", "TechCrunch", "Policy",
     "https://techcrunch.com/2026/01/23/heres-whats-you-should-know-about-the-us-tiktok-deal",
     "Explainer on the January 2026 TikTok USDS Joint Venture."),
    ("TikTok tops 2 billion users", "Jing Daily", "Data",
     "https://jingdaily.com/intels/2026-04/29/tiktok-tops-2-billion-users-shop-gmv-climbs-94-in-2025",
     "Sensor Tower data on users and TikTok Shop growth."),
    ("Social Media Fact Sheet", "Pew Research Center", "Data",
     "https://www.pewresearch.org/internet/fact-sheet/social-media/", "Who uses which platforms, by age and demographics."),
    ("Global Digital Reports", "DataReportal", "Data", "https://datareportal.com/",
     "Free yearly reports on social media use worldwide."),
]

section("Curated Resource Library", "Filter by topic or search by keyword.")
c1, c2 = st.columns([1.2, 1], gap="large")
with c1:
    choice = st.radio("Topic", ["All", "Algorithm", "Data", "Policy", "Tools"], horizontal=True)
with c2:
    query = st.text_input("Search", placeholder="Try “algorithm” or “data”")

shown = [r for r in resources
         if (choice == "All" or r[2] == choice)
         and (not query or query.lower() in (r[0] + r[1] + r[4]).lower())]
if shown:
    html("".join(
        f'<div class="res"><div><h4>{t}</h4><p>{d}</p><span class="src">{s} · {c}</span></div>'
        f'<a class="go" href="{u}" target="_blank" rel="noopener">Open source</a></div>'
        for t, s, c, u, d in shown))
else:
    st.info("No resources match that search. Try a broader word, or set the topic to All.")

section("Feedback", "Tell me which page helped most.")
with st.form("feedback", clear_on_submit=True):
    a, b = st.columns(2)
    a.text_input("Your name")
    b.selectbox("Most useful page", ["Home", "About", "The Algorithm", "Case Study", "Blog & Resources"])
    st.text_area("Comment")
    if st.form_submit_button("Send feedback"):
        st.success("Feedback sent. Thank you.")
footer()
