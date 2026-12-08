import altair as alt
import streamlit as st

INK, PANEL, LINE = "#0D0C14", "#17151F", "#2A2733"
CYAN, PINK, TEXT, MUTED = "#25F4EE", "#FE2C55", "#F2F1F5", "#A3A0AE"


def html(s: str):
    st.markdown(" ".join(line.strip() for line in s.splitlines() if line.strip()), unsafe_allow_html=True)


CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Manrope:wght@400;500;700&display=swap');
:root {{ --ink:{INK}; --panel:{PANEL}; --line:{LINE}; --cyan:{CYAN}; --pink:{PINK}; --text:{TEXT}; --muted:{MUTED}; }}
html, body, [data-testid="stAppViewContainer"], [data-testid="stMarkdownContainer"], p, li, label, input, textarea {{
  font-family: 'Manrope', sans-serif !important; }}
[data-testid="stAppViewContainer"] {{ background: radial-gradient(1200px 600px at 85% -10%, rgba(254,44,85,.10), transparent 60%),
  radial-gradient(900px 500px at -10% 30%, rgba(37,244,238,.07), transparent 60%), var(--ink); }}
[data-testid="stHeader"] {{ background: transparent; }}
#MainMenu, footer, [data-testid="stToolbar"] [data-testid="stToolbarActions"] {{ visibility: hidden; }}
.block-container {{ max-width: 1120px; padding-top: 2.5rem; padding-bottom: 4rem; }}
[data-testid="stSidebar"] {{ background: #0A0910; border-right: 1px solid var(--line); }}
[data-testid="stSidebarNav"] a span {{ font-family: 'Space Grotesk', sans-serif; font-size: 1rem; color: var(--muted); }}
[data-testid="stSidebarNav"] a[aria-current="page"] {{ background: linear-gradient(90deg, rgba(254,44,85,.18), transparent); border-left: 3px solid var(--pink); }}
[data-testid="stSidebarNav"] a[aria-current="page"] span {{ color: var(--text); }}
h1, h2, h3, h4 {{ font-family: 'Space Grotesk', sans-serif !important; color: var(--text); letter-spacing: -.02em; }}
p, li {{ color: #D6D4DD; line-height: 1.65; }}
a {{ color: var(--cyan) !important; text-decoration: none !important; }}
a:hover {{ text-decoration: underline !important; }}
a:focus-visible, button:focus-visible {{ outline: 2px solid var(--cyan); outline-offset: 3px; }}

.hero {{ display: grid; grid-template-columns: 1.35fr .9fr; gap: 3rem; align-items: center; padding: 1rem 0 3rem; border-bottom: 1px solid var(--line); margin-bottom: 3rem; }}
.hero h1 {{ font-size: clamp(2.6rem, 6vw, 4.6rem); line-height: .98; margin: 0 0 1.4rem; font-weight: 700;
  text-shadow: -3px 0 0 rgba(37,244,238,.85), 3px 0 0 rgba(254,44,85,.85); }}
.hero p.lead {{ font-size: 1.15rem; color: #CFCCD8; max-width: 34rem; margin: 0 0 2rem; }}
.facts {{ display: flex; gap: 2.2rem; flex-wrap: wrap; }}
.facts div b {{ display: block; font-family: 'Space Grotesk', sans-serif; font-size: 1.7rem; color: var(--text); }}
.facts div span {{ color: var(--muted); font-size: .9rem; }}
.page-hero {{ padding: .5rem 0 2.4rem; border-bottom: 1px solid var(--line); margin-bottom: 2.6rem; }}
.page-hero h1 {{ font-size: clamp(2.2rem, 5vw, 3.6rem); line-height: 1.02; margin: 0 0 1rem; text-shadow: -2px 0 0 rgba(37,244,238,.8), 2px 0 0 rgba(254,44,85,.8); }}
.page-hero p {{ font-size: 1.12rem; color: #CFCCD8; max-width: 40rem; margin: 0; }}
.page-hero .kicker {{ color: var(--muted); font-size: .95rem; margin-bottom: .8rem; display: block; }}

.phone {{ justify-self: center; width: 260px; height: 500px; border-radius: 38px; background: #000; padding: 12px;
  border: 1px solid #2f2c38; box-shadow: 0 30px 80px rgba(0,0,0,.6), -14px 0 60px rgba(37,244,238,.12), 14px 0 60px rgba(254,44,85,.14); }}
.screen {{ height: 100%; border-radius: 28px; overflow: hidden; position: relative; background: #101018; }}
.feed {{ animation: feed 14s ease-in-out infinite; }}
.clip {{ height: 476px; padding: 1.2rem; display: flex; flex-direction: column; justify-content: flex-end; position: relative; }}
.clip .tab {{ position: absolute; top: 1rem; left: 0; right: 0; text-align: center; font-size: .85rem; color: #fff; }}
.clip .tab b {{ border-bottom: 2px solid #fff; padding-bottom: 2px; }}
.clip .side {{ position: absolute; right: .8rem; bottom: 6rem; display: flex; flex-direction: column; gap: 1rem; text-align: center; font-size: .7rem; color: #fff; }}
.clip .side i {{ font-style: normal; font-size: 1.3rem; display: block; }}
.clip h5 {{ color: #fff; margin: 0 0 .3rem; font-family: 'Space Grotesk', sans-serif; font-size: .95rem; }}
.clip p {{ color: #e6e6ea; font-size: .78rem; margin: 0; line-height: 1.4; max-width: 80%; }}
.c1 {{ background: linear-gradient(160deg, #1d1a2b 0%, #3b1022 100%); }}
.c2 {{ background: linear-gradient(160deg, #0f2a2c 0%, #121025 100%); }}
.c3 {{ background: linear-gradient(160deg, #2b1220 0%, #0f2427 100%); }}
@keyframes feed {{ 0%,26% {{ transform: translateY(0); }} 33%,59% {{ transform: translateY(-476px); }} 66%,92% {{ transform: translateY(-952px); }} 100% {{ transform: translateY(0); }} }}
@media (prefers-reduced-motion: reduce) {{ .feed {{ animation: none; }} }}

.section {{ margin: 3.2rem 0 1.4rem; }}
.section h2 {{ font-size: 2rem; margin: 0 0 .5rem; }}
.section p {{ color: var(--muted); max-width: 42rem; margin: 0; }}
.rows {{ border-top: 1px solid var(--line); }}
.row {{ display: grid; grid-template-columns: 220px 1fr; gap: 1.5rem; padding: 1.3rem 0; border-bottom: 1px solid var(--line); }}
.row h4 {{ margin: 0; font-size: 1.15rem; }}
.row p {{ margin: 0; color: #CFCCD8; }}
.panel {{ background: var(--panel); border: 1px solid var(--line); border-radius: 16px; padding: 1.5rem 1.6rem; }}
.panel h4 {{ margin: 0 0 .5rem; font-size: 1.15rem; }}
.panel p {{ margin: 0; color: #CFCCD8; }}
.panel.feature {{ border-left: 3px solid var(--pink); margin-bottom: 1.2rem; }}
.grid3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; }}
.grid2 {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem; }}
.steps {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: 0; counter-reset: s; border-top: 2px solid var(--line); }}
.step {{ padding: 1.1rem 1rem 0 0; position: relative; }}
.step::before {{ counter-increment: s; content: counter(s); position: absolute; top: -15px; left: 0; width: 28px; height: 28px; border-radius: 50%;
  background: var(--ink); border: 2px solid var(--cyan); color: var(--cyan); font: 700 .8rem 'Space Grotesk', sans-serif; display: grid; place-items: center; }}
.step:last-child::before {{ border-color: var(--pink); color: var(--pink); }}
.step h4 {{ margin: 1rem 0 .3rem; font-size: 1rem; }}
.step p {{ margin: 0; font-size: .9rem; color: var(--muted); }}
.quote {{ font-family: 'Space Grotesk', sans-serif; font-size: 1.6rem; line-height: 1.3; color: var(--text); padding: 1.6rem 0 1.6rem 1.6rem;
  border-left: 3px solid; border-image: linear-gradient(var(--cyan), var(--pink)) 1; margin: 2.5rem 0; max-width: 46rem; }}
.chip {{ display: inline-block; border: 1px solid var(--line); color: #CFCCD8; border-radius: 999px; padding: .35rem .9rem; margin: 0 .4rem .5rem 0; font-size: .88rem; }}
.res {{ display: grid; grid-template-columns: 1fr auto; gap: 1rem; align-items: center; padding: 1.1rem 0; border-bottom: 1px solid var(--line); }}
.res h4 {{ margin: 0 0 .2rem; font-size: 1.08rem; }}
.res p {{ margin: 0; color: var(--muted); font-size: .92rem; }}
.res .src {{ color: var(--muted); font-size: .85rem; }}
.res a.go {{ border: 1px solid var(--line); border-radius: 999px; padding: .45rem 1rem; font-size: .88rem; white-space: nowrap; }}
.res a.go:hover {{ border-color: var(--cyan); text-decoration: none !important; }}
.foot {{ margin-top: 4.5rem; padding-top: 1.4rem; border-top: 1px solid var(--line); color: var(--muted); font-size: .85rem; display: flex; justify-content: space-between; flex-wrap: wrap; gap: .5rem; }}
.foot p {{ color: var(--muted); margin: 0; font-size: .85rem; }}

[data-testid="stExpander"] {{ background: var(--panel); border: 1px solid var(--line); border-radius: 14px; }}
[data-testid="stExpander"] summary p {{ font-family: 'Space Grotesk', sans-serif; font-size: 1.05rem; color: var(--text); }}
[data-testid="stForm"] {{ background: var(--panel); border: 1px solid var(--line); border-radius: 16px; padding: 1.5rem; }}
.stButton button, [data-testid="stFormSubmitButton"] button {{ background: var(--pink); color: #fff; border: 0; border-radius: 999px; padding: .5rem 1.4rem; font-weight: 700; }}
[data-testid="stMetricValue"] {{ font-family: 'Space Grotesk', sans-serif; }}

@media (max-width: 820px) {{
  .hero {{ grid-template-columns: 1fr; gap: 2rem; }}
  .phone {{ display: none; }}
  .grid3, .grid2 {{ grid-template-columns: 1fr; }}
  .row {{ grid-template-columns: 1fr; gap: .4rem; }}
  .steps {{ grid-template-columns: 1fr; border-top: 0; border-left: 2px solid var(--line); padding-left: 1.4rem; }}
  .step {{ padding: 0 0 1.4rem; }}
  .step::before {{ left: -2.35rem; top: 0; }}
  .step h4 {{ margin-top: .2rem; }}
}}
</style>
"""


def setup(title: str):
    st.set_page_config(page_title=f"{title} · TikTok & the Future of Digital Media", page_icon="assets/logo.png", layout="wide")
    st.logo("assets/logo.png", size="large")
    st.markdown(CSS, unsafe_allow_html=True)
    st.sidebar.caption("A Lab 2 website on how TikTok is reshaping media, marketing and culture.")


def page_hero(kicker: str, title: str, lead: str):
    html(f'<div class="page-hero"><span class="kicker">{kicker}</span><h1>{title}</h1><p>{lead}</p></div>')


def section(title: str, lead: str = ""):
    html(f'<div class="section"><h2>{title}</h2>{f"<p>{lead}</p>" if lead else ""}</div>')


def footer():
    html('<div class="foot"><p>TikTok &amp; the Future of Digital Media — Lab 2: Website Development</p>'
         '<p>Student project. Not affiliated with TikTok or ByteDance.</p></div>')


def chart(df, x, y, color=PINK, sort=None, height=280, fmt=None):
    base = alt.Chart(df).mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6, color=color).encode(
        x=alt.X(x, sort=sort, axis=alt.Axis(labelAngle=0, title=None)),
        y=alt.Y(y, axis=alt.Axis(title=None, grid=True, **({"format": fmt} if fmt else {}))),
        tooltip=[x, y],
    )
    c = base.properties(height=height, background="transparent").configure_view(stroke=None).configure_axis(
        labelColor=MUTED, domainColor=LINE, gridColor=LINE, tickColor=LINE, labelFont="Manrope", labelFontSize=12)
    st.altair_chart(c, use_container_width=True)
