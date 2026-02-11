import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ================= CONFIG =================
st.set_page_config(
    page_title="Dashboard Kuesioner - Electric Blue",
    layout="wide"
)

# ================= CUSTOM CSS (ELECTRIC BLUE THEME) =================
st.markdown("""
<style>
    .main {
        background-color: #000b1e; /* Biru sangat gelap untuk kontras */
    }
    h1, h2, h3 {
        color: #00e5ff; /* Cyan/Electric Blue */
        text-shadow: 0px 0px 10px rgba(0, 229, 255, 0.3);
    }
    .stMetric {
        background-color: #001a33;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #00e5ff;
    }
    [data-testid="stMetricValue"] {
        color: #00e5ff;
    }
</style>
""", unsafe_allow_html=True)

# ================= LOAD DATA =================
# Pastikan file data_kuesioner.xlsx ada di direktori yang sama
df = pd.read_excel("data_kuesioner.xlsx")
questions = [f"Q{i}" for i in range(1, 18)]

score_map = {
    "SS": 6, "S": 5, "CS": 4,
    "CTS": 3, "TS": 2, "STS": 1
}

# ===== ELECTRIC BLUE COLOR PALETTE =====
# Menggunakan gradasi dari Cyan ke Deep Blue
color_map = {
    "SS": "#00e5ff",   # Electric Cyan
    "S": "#00b0ff",    # Vivid Blue
    "CS": "#0081ff",   # Azure
    "CTS": "#448aff",  # Soft Blue
    "TS": "#2962ff",   # Intense Blue
    "STS": "#1a237e"   # Indigo Deep
}

# ================= SIDEBAR =================
st.sidebar.title("⚡ Filter Dashboard")

selected_questions = st.sidebar.multiselect(
    "Pilih Pertanyaan",
    questions,
    default=questions
)

filtered_df = df[selected_questions]
filtered_answers = filtered_df.stack()

# ================= HEADER =================
st.title("⚡ Dashboard Analisis Kuesioner")
st.markdown("Visualisasi data kuesioner dengan tema **Electric Blue**")

# ================= KPI =================
score_df = filtered_df.replace(score_map)
avg_total = score_df.mean().mean()

total_responden = len(df)
total_jawaban = len(filtered_answers)
skala_terbanyak = filtered_answers.value_counts().idxmax()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Responden", total_responden)
c2.metric("Total Jawaban", total_jawaban)
c3.metric("Skala Dominan", skala_terbanyak)
c4.metric("Rata-rata Skor", f"{avg_total:.2f}")

st.divider()

# ================= GAUGE =================
st.subheader("💙 Tingkat Kepuasan")

fig_gauge = go.Figure(go.Indicator(
    mode="gauge+number",
    value=avg_total,
    gauge={
        'axis': {'range': [1, 6], 'tickcolor': "#00e5ff"},
        'bar': {'color': "#00e5ff"},
        'bgcolor': "#001a33",
        'steps': [
            {'range': [1, 3], 'color': "#00264d"},
            {'range': [3, 4], 'color': "#004080"},
            {'range': [4, 6], 'color': "#0059b3"}
        ],
        'threshold': {
            'line': {'color': "white", 'width': 4},
            'thickness': 0.75,
            'value': avg_total
        }
    }
))

fig_gauge.update_layout(paper_bgcolor="rgba(0,0,0,0)", font={'color': "#00e5ff"})
st.plotly_chart(fig_gauge, use_container_width=True)

# ================= DISTRIBUSI =================
st.subheader("Distribusi Jawaban")

count_scale = filtered_answers.value_counts().reset_index()
count_scale.columns = ["Skala", "Jumlah"]

col1, col2 = st.columns(2)

with col1:
    fig_bar = px.bar(
        count_scale,
        x="Skala",
        y="Jumlah",
        color="Skala",
        color_discrete_map=color_map,
        template="plotly_dark"
    )
    fig_bar.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_bar, use_container_width=True)

with col2:
    fig_pie = px.pie(
        count_scale,
        names="Skala",
        values="Jumlah",
        color="Skala",
        color_discrete_map=color_map,
        template="plotly_dark"
    )
    fig_pie.update_layout(paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_pie, use_container_width=True)

# ================= STACKED BAR =================
st.subheader("Distribusi per Pertanyaan")

stacked = filtered_df.apply(pd.Series.value_counts).fillna(0)
stacked = stacked.T

fig_stack = px.bar(
    stacked,
    barmode="stack",
    color_discrete_map=color_map,
    template="plotly_dark"
)
fig_stack.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")

st.plotly_chart(fig_stack, use_container_width=True)

# ================= RATA-RATA =================
st.subheader("Rata-rata Skor")

avg_score = score_df.mean().reset_index()
avg_score.columns = ["Pertanyaan", "Rata-rata"]

fig_avg = px.bar(
    avg_score,
    x="Pertanyaan",
    y="Rata-rata",
    color="Rata-rata",
    color_continuous_scale="Blues", # Menggunakan skala warna Biru
    template="plotly_dark"
)

st.plotly_chart(fig_avg, use_container_width=True)

# ================= HEATMAP =================
st.subheader("Heatmap Jawaban")

heatmap_data = filtered_df.apply(pd.Series.value_counts).fillna(0)

fig_heatmap = px.imshow(
    heatmap_data,
    text_auto=True,
    color_continuous_scale="Blues",
    template="plotly_dark"
)

st.plotly_chart(fig_heatmap, use_container_width=True)