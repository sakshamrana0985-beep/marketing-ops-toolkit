"""LeadLens as a Streamlit form. Run: streamlit run leadlens/app.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import streamlit as st                    # noqa: E402
from search import build_index, search    # noqa: E402

st.set_page_config(page_title="LeadLens", layout="wide")
st.title("LeadLens")
st.caption("Type an event or a city. The list used to mean searching dozens of "
           "spreadsheets by hand, so most of the time nobody did it.")

rows, unmatched = build_index()

col1, col2, col3 = st.columns(3)
event = col1.selectbox("Event", [""] + sorted({r["last_event"] for r in rows}))
city = col2.selectbox("City", [""] + sorted({r["city"] for r in rows}))
region = col3.selectbox("Region", [""] + sorted({r["region"] for r in rows}))

hits = search(rows, event or None, city or None, region or None)
st.write("**%d contacts**" % len(hits))
st.dataframe(hits, use_container_width=True)

if unmatched:
    with st.expander("%d rows could not be matched to an account" % len(unmatched)):
        st.caption("Left out on purpose. A wrong merge hides one customer's "
                   "contacts inside another's, which is worse than a gap.")
        st.dataframe(unmatched, use_container_width=True)
