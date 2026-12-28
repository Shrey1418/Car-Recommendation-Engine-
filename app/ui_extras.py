"""CRAMAS: top-right About panel and Light/Dark switch.

Dark is the default and uses the theme already set in .streamlit/config.toml.
Light mode is a CSS layer that is added on top, only for the viewer who turns it on.
"""

import streamlit as st

TOPBAR_CSS = """
<style>
.st-key-topbar { margin-top: 0; margin-bottom: 0.25rem; padding-top: 0.25rem; }
.st-key-topbar [data-testid="stHorizontalBlock"] { justify-content: flex-end;
  align-items: center; gap: 0.75rem; }
.st-key-topbar [data-testid="stColumn"] { flex: 0 0 auto !important;
  width: auto !important; min-width: 0 !important; }
[data-testid="stPopoverBody"] { width: min(540px, 92vw); max-height: 78vh; overflow-y: auto; }
[data-testid="stPopoverBody"] h3 { font-size: 1.1rem; margin-top: 0.6rem; }
</style>
"""

LIGHT_CSS = """
<style>
:root { color-scheme: light; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"],
[data-testid="stHeader"], [data-testid="stBottom"] { background: #F7F9FB !important; }
.stApp, .stApp p, .stApp li, .stApp label, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
[data-testid="stMarkdownContainer"], [data-testid="stWidgetLabel"] p,
[data-testid="stMetricLabel"] p, [data-testid="stMetricValue"],
[data-testid="stExpander"] summary p { color: #0F1419; }
[data-testid="stCaptionContainer"], .stApp small { color: #4B5B6B !important; }
.stApp a { color: #0369A1; }

/* cards and boxes */
.st-key-qa, [data-testid="stVerticalBlockBorderWrapper"] {
  background: #FFFFFF !important; border-color: #D9E1E8 !important; }
[data-testid="stExpander"] details { background: #FFFFFF !important;
  border-color: #D9E1E8 !important; }
[data-testid="stAlert"] { background: #EEF3F7 !important; }
[data-testid="stAlert"] * { color: #0F1419 !important; }

/* inputs and dropdowns */
[data-baseweb="select"] > div, [data-baseweb="input"] > div, input, textarea {
  background: #FFFFFF !important; border-color: #C5D0DA !important; color: #0F1419 !important; }
[data-baseweb="select"] span, [data-baseweb="select"] div { color: #0F1419; }
[data-baseweb="tag"] { background: #E0F2FE !important; }
[data-baseweb="tag"] span { color: #0C4A6E !important; }
[data-baseweb="popover"] > div, [data-testid="stPopoverBody"],
ul[role="listbox"], [data-baseweb="menu"] { background: #FFFFFF !important; color: #0F1419 !important; }
li[role="option"], [data-baseweb="menu"] li { background: #FFFFFF !important; color: #0F1419 !important; }
li[role="option"]:hover, li[aria-selected="true"] { background: #E8F1F8 !important; }

/* buttons, popover button, toggle label */
[data-testid="stPopover"] button, .stButton button { background: #FFFFFF !important;
  border: 1px solid #C5D0DA !important; color: #0F1419 !important; }
[data-testid="stPopover"] button p, .stButton button p { color: #0F1419 !important; }
[data-testid="stCheckbox"] label p, [data-testid="stRadio"] label p,
[data-testid="stToggle"] label p { color: #0F1419; }
[data-testid="stSlider"] [data-testid="stTickBarMin"],
[data-testid="stSlider"] [data-testid="stTickBarMax"],
[data-testid="stSlider"] [data-testid="stThumbValue"] { color: #0F1419; }
[data-testid="stSliderThumbValue"] { color: #0369A1 !important; }

/* radio and checkbox circles that were drawn for dark */
label[data-baseweb="radio"] > div:first-child { background: #FFFFFF !important;
  border: 2px solid #8FA0B0 !important; }
label[data-baseweb="radio"]:has(input:checked) > div:first-child {
  background: #38BDF8 !important; border-color: #38BDF8 !important; }
label[data-baseweb="radio"]:has(input:not(:checked)) > div:first-child > div {
  background: transparent !important; }
label[data-baseweb="checkbox"]:has(input:not(:checked)) > span:first-of-type {
  background: #FFFFFF !important; border-color: #8FA0B0 !important; }

/* the custom HTML table: it was drawn for dark, so flip it */
.cr-wrap { color: #E8EDF2; filter: invert(1) hue-rotate(180deg); }
</style>
"""

ABOUT_MD = """
### What is CRAMAS?
CRAMAS helps you shortlist a car in India. You tell it your budget, seats, fuel, city and what
matters most to you. It then ranks the on-sale cars in our data, up to ₹50 lakh ex-showroom,
and shows you the best few with the reasons.

**How it ranks:** each car gets a score from three things: what it costs you over 5 years,
what it costs to run per km, and how it did in crash tests. A method called TOPSIS picks the
cars that come closest to the ideal mix for your priority.

### How to use it
1. **What matters to you:** pick balanced, safety first, or lowest cost to own.
2. **Price range and minimum seats:** set your budget and family size.
3. **Fuel types, city and gearbox:** the city decides the fuel price used.
4. **Charging:** if you are looking at an EV, say whether you can charge at home.
5. **Read the top 3 picks**, then scroll to the table to sort, filter and compare more cars.
6. **Open the official page** on a pick for features and comfort. These are not scored.

### How to read the numbers
- **Index rating:** a fixed 0 to 100 score, the same for everyone.
- **Your rating:** the same method, using your priority, among the cars you filtered.
- **Rated on:** compare ratings only within the same value (With safety, Cost only, All together).
- **Not rated in our data** means no crash-test result was found. It does not mean unsafe.

### What it does not do
- Cost means ex-showroom price plus fuel over 5 years. Tax, insurance and service are not included.
- City fuel prices come from energy.thecore.in (Oct 2026), an aggregator, not an official list.
- Diesel data is incomplete for some models. The app warns you when this affects your search.
- This is a shortlist tool, not buying advice. Always test drive before you decide.
"""


def theme_is_light() -> bool:
    return bool(st.session_state.get("light_mode", False))


def render_top_bar() -> None:
    """Call once, near the top of main(), before the title."""
    if "light_mode" not in st.session_state:
        st.session_state["light_mode"] = st.query_params.get("theme") == "light"

    st.markdown(TOPBAR_CSS, unsafe_allow_html=True)
    with st.container(key="topbar"):
        about_col, theme_col = st.columns(2)
        with about_col:
            with st.popover("About"):
                st.markdown(ABOUT_MD)
        with theme_col:
            st.toggle("Light mode", key="light_mode")

    light = theme_is_light()
    st.query_params["theme"] = "light" if light else "dark"
    if light:
        st.markdown(LIGHT_CSS, unsafe_allow_html=True)