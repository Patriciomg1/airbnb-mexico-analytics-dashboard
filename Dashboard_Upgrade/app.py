"""Interactive listing analytics prototype.

Default source is deterministic synthetic demonstration data, not real Airbnb
listings. An external dataset can be inspected privately by the operator.
"""
from __future__ import annotations

import io
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.data import missingness_table, prepare_listings, read_archive, read_uploaded_csv
from src.modeling import fit_price_model

ROOT = Path(__file__).resolve().parent
DEMO_PATH = ROOT / "data" / "demo_listings.csv"
ARCHIVE_PATH = ROOT / "mexico_limp.csv.zip"

st.set_page_config(
    page_title="Mexico | Listing Analytics",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.block-container {padding-top: 2.1rem; max-width: 1280px;}
h1, h2, h3 {letter-spacing: -0.028em;}
[data-testid="stMetric"] {background: #f3f7f9; border: 1px solid #e2edf1;
 border-radius: 12px; padding: 18px 16px;}
[data-testid="stSidebar"] {border-right: 1px solid #dfebee;}
</style>
""", unsafe_allow_html=True)


@st.cache_data(show_spinner="Loading demo data…")
def load_demo() -> pd.DataFrame:
    if not DEMO_PATH.exists():
        raise FileNotFoundError("Synthetic demo CSV missing. Run python scripts/generate_demo_data.py")
    return prepare_listings(pd.read_csv(DEMO_PATH))


@st.cache_data(show_spinner="Loading repository ZIP…")
def load_repository_archive() -> tuple[pd.DataFrame, str]:
    return read_archive(ARCHIVE_PATH)


@st.cache_data(show_spinner="Processing your upload…")
def load_uploaded(upload_bytes: bytes, name: str) -> tuple[pd.DataFrame, str]:
    if name.lower().endswith(".csv"):
        return read_uploaded_csv(upload_bytes), name
    if name.lower().endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(upload_bytes)) as zf:
            csvs = [m for m in zf.infolist() if not m.is_dir() and m.filename.lower().endswith(".csv")]
            if not csvs:
                raise ValueError("No CSV found inside the ZIP archive.")
            csv = max(csvs, key=lambda m: m.file_size)
            if csv.file_size > 300_000_000:
                raise ValueError("The uncompressed CSV is too large (limit: 300 MB).")
            with zf.open(csv) as f:
                df = pd.read_csv(f, nrows=120_000, low_memory=False)
            return prepare_listings(df), csv.filename
    raise ValueError("Only CSV and ZIP uploads are supported.")


def pretty_number(v: float | int, decimals: int = 0) -> str:
    return f"{v:,.{decimals}f}"


def annotated_chart(fig: go.Figure) -> go.Figure:
    fig.update_layout(
        template="plotly_white", margin=dict(l=16, r=12, t=45, b=18),
        height=365, legend_title_text="", font=dict(family="Arial", size=12),
    )
    return fig


st.sidebar.markdown("## 🏡 Data source")
source = st.sidebar.radio(
    "Choose the data you want to inspect",
    ["Synthetic demo (recommended)", "My own CSV / ZIP upload", "Existing repository ZIP (unverified)"],
    index=0,
)

if source == "Synthetic demo (recommended)":
    st.sidebar.success("Fully synthetic data. Safe for a public demonstration.")
    label = "Synthetic demo · illustrative prices (no real currency)"
    try:
        data = load_demo()
    except (ValueError, OSError, pd.errors.ParserError) as exc:
        st.error(f"Could not load demo data: {exc}")
        st.stop()
elif_source = source == "My own CSV / ZIP upload"
if elif_source:
    st.sidebar.warning("Use only data you are entitled to process. Uploads are not saved to the repository by this app.")
    upload = st.sidebar.file_uploader("Upload a CSV or ZIP", type=["csv", "zip"])
    if upload is None:
        st.info("Choose a CSV or ZIP in the sidebar to begin, or switch to the synthetic demo.")
        st.stop()
    label = f"Uploaded data · {upload.name} · currency unverified"
    try:
        data, member_name = load_uploaded(upload.getvalue(), upload.name)
    except (ValueError, OSError, KeyError, zipfile.BadZipFile, pd.errors.ParserError) as exc:
        st.error(f"Could not read the uploaded data: {exc}")
        st.stop()
    st.sidebar.caption(f"Detected source: {member_name}")
if source == "Existing repository ZIP (unverified)":
    st.sidebar.warning("Original archive source and redistribution rights are unverified. Use only with permission.")
    if not ARCHIVE_PATH.exists():
        st.info("The existing `mexico_limp.csv.zip` was not found. Use the synthetic demo or upload an authorized CSV/ZIP.")
        st.stop()
    label = "Original repository ZIP · currency and provenance unverified"
    try:
        data, member_name = load_repository_archive()
    except (ValueError, OSError, zipfile.BadZipFile, pd.errors.ParserError) as exc:
        st.error(f"Could not read the existing ZIP: {exc}")
        st.stop()
    st.sidebar.caption(f"Reading ZIP entry: {member_name}")

st.title("Mexico Listing Analytics")
st.caption("Interactive exploratory dashboard · Python · Streamlit · Plotly · scikit-learn")
st.info(f"**Active dataset:** {label}. This is an educational prototype, not an Airbnb-affiliated product or a validated pricing service.")

filtered = data.copy()
with st.sidebar:
    st.divider()
    st.markdown("## 🔎 Filters")
    for field, name in [("city", "City"), ("room_type", "Room type")]:
        if field in filtered:
            options = sorted(filtered[field].dropna().astype(str).unique().tolist())
            if len(options) >= 2:
                picked = st.multiselect(name, options, default=options)
                filtered = filtered[filtered[field].isin(picked)]
    if "accommodates" in filtered and filtered["accommodates"].notna().any():
        cap_series = filtered["accommodates"].dropna()
        cap_min = int(max(0, cap_series.min()))
        cap_max = int(min(30, cap_series.max()))
        if cap_min < cap_max:
            cap_range = st.slider("Guest capacity", cap_min, cap_max, (cap_min, cap_max))
            filtered = filtered[filtered["accommodates"].between(*cap_range)]
    st.divider()
    st.caption("All insights depend on the chosen dataset and current filters.")

if filtered.empty:
    st.warning("No listings match your filters. Change the selections in the sidebar.")
    st.stop()

price_available = "price" in filtered and (filtered["price"] > 0).any()
col_a, col_b, col_c, col_d = st.columns(4)
col_a.metric("Listings", pretty_number(len(filtered)))
col_b.metric("Fields analyzed", str(len(filtered.columns)))
if price_available:
    positive_prices = filtered.loc[filtered.price > 0, "price"].dropna()
    col_c.metric("Median listed price", pretty_number(float(positive_prices.median())))
else:
    col_c.metric("Median listed price", "N/A")
if "accommodates" in filtered:
    col_d.metric("Median guest capacity", pretty_number(float(filtered.accommodates.median()), 1))
else:
    col_d.metric("Median guest capacity", "N/A")

st.caption("Prices are shown in source units only. The demo uses invented illustrative values; other data may have unverified currency.")
overview, explorer, quality, modeling = st.tabs(["📊 Overview", "🔎 Explore", "🧹 Data quality", "📈 Price modeling"])

with overview:
    left, right = st.columns(2, gap="large")
    with left:
        if price_available:
            q99 = float(positive_prices.quantile(.99))
            to_plot = positive_prices[positive_prices <= q99]
            if len(to_plot) >= 5:
                hist = px.histogram(x=to_plot, nbins=45,
                    labels={"x": "Listed price (source units)", "y": "Count"},
                    title="Price distribution (up to 99th percentile)",
                    color_discrete_sequence=["#1a8492"])
                st.plotly_chart(annotated_chart(hist), use_container_width=True)
            st.caption("Visual capped at the 99th percentile; KPIs and models use the full selected data.")
        else:
            st.info("No recognized positive price column is available for a price distribution.")
    with right:
        if "room_type" in filtered and filtered.room_type.notna().any():
            counts = filtered.room_type.value_counts().head(12).rename_axis("Room type").reset_index(name="Listings")
            bar = px.bar(counts, x="Listings", y="Room type", orientation="h", title="Listings by room type",
                         color_discrete_sequence=["#12425a"])
            bar.update_layout(yaxis={"categoryorder": "total ascending"})
            st.plotly_chart(annotated_chart(bar), use_container_width=True)
        elif "city" in filtered and filtered.city.notna().any():
            counts = filtered.city.value_counts().head(12).rename_axis("City").reset_index(name="Listings")
            bar = px.bar(counts, x="City", y="Listings", title="Listings by city",
                         color_discrete_sequence=["#12425a"])
            st.plotly_chart(annotated_chart(bar), use_container_width=True)
        else:
            st.info("A room-type or city field is required for category comparison.")

    if price_available and "city" in filtered and filtered.city.notna().any():
        city_prices = filtered.loc[filtered.price > 0].groupby("city", observed=True).agg(
            median_price=("price", "median"), listings=("price", "size")
        ).reset_index().query("listings >= 3").sort_values("median_price", ascending=False).head(15)
        if not city_prices.empty:
            fig = px.bar(city_prices, x="city", y="median_price", custom_data=["listings"],
                title="Median listed price by city (at least 3 listings)",
                labels={"city": "City", "median_price": "Median price (source units)"},
                color_discrete_sequence=["#d48555"])
            fig.update_traces(hovertemplate="%{x}<br>Median price: %{y:,.0f}<br>Listings: %{customdata[0]}<extra></extra>")
            st.plotly_chart(annotated_chart(fig), use_container_width=True)

with explorer:
    st.subheader("Explore relationships")
    numbers = [c for c in filtered.select_dtypes(include="number") if filtered[c].notna().sum() > 5]
    if len(numbers) >= 2:
        xc, yc = st.columns(2)
        default_x = numbers.index("accommodates") if "accommodates" in numbers else 0
        default_y = numbers.index("price") if "price" in numbers else min(1, len(numbers)-1)
        x = xc.selectbox("X axis", numbers, index=default_x)
        y = yc.selectbox("Y axis", numbers, index=default_y)
        selection = filtered[[x, y] + (["room_type"] if "room_type" in filtered else [])].dropna(subset=[x, y])
        if len(selection) > 5000:
            selection = selection.sample(5000, random_state=42)
        scatter = px.scatter(selection, x=x, y=y,
            color="room_type" if "room_type" in selection else None,
            opacity=.5, title="Interactive feature comparison")
        st.plotly_chart(annotated_chart(scatter), use_container_width=True)
        st.caption("Associations shown in charts are descriptive and do not establish causality.")
    else:
        st.info("At least two numeric fields are needed to generate an exploratory scatter plot.")
    with st.expander("Preview selected dataset"):
        st.dataframe(filtered.head(150), use_container_width=True, hide_index=True)

with quality:
    st.subheader("Data quality overview")
    missing = missingness_table(filtered)
    st.dataframe(missing, use_container_width=True, hide_index=True)
    if missing["Missing (%)"].gt(0).any():
        chart = px.bar(missing.head(15), x="Column", y="Missing (%)", title="Missing values by field",
                       color_discrete_sequence=["#1a8492"])
        st.plotly_chart(annotated_chart(chart), use_container_width=True)
    else:
        st.success("No missing values were found in the recognized analytical fields of this filtered dataset.")
    st.caption("Fields are normalized and limited to a non-identifying allowlist; this is not a full privacy or source-license audit.")

with modeling:
    st.subheader("Holdout evaluation · exploratory price model")
    st.write("Train a regularized regression on the current filtered data and compare it with a simple median-price baseline. Models are educational, not valuation advice.")
    if not price_available:
        st.info("Price modeling requires a positive numeric `price` column.")
    elif st.button("Evaluate model", type="primary"):
        with st.spinner("Fitting regression and evaluating the holdout set…"):
            try:
                result = fit_price_model(filtered)
                st.caption(f"{result['rows']:,} records · {result['train_rows']:,} training · {result['test_rows']:,} holdout · 80/20 split · seed 42")
                s1, s2, s3 = st.columns(3)
                s1.metric("Model MAE", pretty_number(result["model_metrics"]["mae"], 1),
                          delta=f"Baseline {result['baseline_metrics']['mae']:,.1f}", delta_color="off")
                s2.metric("Model RMSE", pretty_number(result["model_metrics"]["rmse"], 1),
                          delta=f"Baseline {result['baseline_metrics']['rmse']:,.1f}", delta_color="off")
                s3.metric("Holdout R²", f"{result['model_metrics']['r2']:.3f}",
                          delta=f"Baseline {result['baseline_metrics']['r2']:.3f}", delta_color="off")
                st.dataframe(pd.DataFrame({"Model": result["model_metrics"],
                                           "Median baseline": result["baseline_metrics"]}).round(3),
                             use_container_width=True)
                points = pd.DataFrame({"Actual price": result["test_actual"],
                                       "Predicted price": result["test_predicted"]})
                if len(points) > 1800:
                    points = points.sample(1800, random_state=42)
                fig = px.scatter(points, x="Actual price", y="Predicted price", opacity=.4,
                                 title="Actual vs. predicted · holdout sample")
                max_price = float(max(points.max()))
                fig.add_shape(type="line", x0=0, y0=0, x1=max_price, y1=max_price,
                              line=dict(color="#b15e51", dash="dash"))
                st.plotly_chart(annotated_chart(fig), use_container_width=True)
                st.caption("Imputation, scaling, and encoding are fitted on training records only. No model selection or hyperparameter tuning is performed here.")
                st.write("**Predictors used:** " + ", ".join(result["features"]))
            except (ValueError, TypeError) as exc:
                st.error(f"Model evaluation unavailable: {exc}")
    else:
        st.caption("Run evaluation when ready. Model execution is optional and uses the selected dataset.")

st.divider()
st.caption("Independent educational portfolio project by Patricio Mijares González · Not affiliated with Airbnb · [GitHub](https://github.com/Patriciomg1) · [Portfolio](https://patriciomg1.github.io/)")
