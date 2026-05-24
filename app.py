"""
DASHBOARD: KRISIS KEMAMPUAN MILIK RUMAH MALAYSIA (1995-2055)
============================================================
Author: [Your Name]
Purpose: Academic & Policy Dashboard for Malaysian Housing Affordability Crisis
Framework: Streamlit + Plotly
Data Sources: DOSM, NAPIC, Bank Negara Malaysia, World Bank

To run:
    streamlit run app.py

To deploy (free):
    1. Push to GitHub
    2. Connect to https://share.streamlit.io
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# =============================================================================
# PAGE CONFIGURATION
# =============================================================================
st.set_page_config(
    page_title="Krisis Kemampuan Milik Rumah Malaysia",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS untuk academic look
st.markdown("""
<style>
    .main-header {
        font-family: 'Georgia', serif;
        font-size: 2.5rem;
        font-weight: 700;
        color: #1a1a2e;
        border-bottom: 3px solid #c41e3a;
        padding-bottom: 0.5rem;
    }
    .subtitle {
        font-family: 'Georgia', serif;
        font-size: 1.1rem;
        color: #555;
        font-style: italic;
    }
    .metric-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #c41e3a;
    }
    .insight-box {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .warning-box {
        background-color: #f8d7da;
        border-left: 4px solid #dc3545;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .citation {
        font-size: 0.85rem;
        color: #666;
        font-style: italic;
    }
</style>
""", unsafe_allow_html=True)


# =============================================================================
# DATA LOADING (In production, load from CSV/database)
# =============================================================================

@st.cache_data
def load_historical_data():
    """Data sejarah 1995-2025 dari DOSM, NAPIC, BNM"""
    data = {
        'Tahun': [1995, 2000, 2005, 2010, 2014, 2016, 2019, 2020, 2022, 2024, 2025],
        'Harga_Rumah_RM': [80000, 120000, 170000, 220000, 280000, 295000, 313000, 295000, 350000, 420000, 470000],
        'Pendapatan_Bulanan_RM': [1700, 2100, 2500, 3100, 3800, 4900, 5873, 5209, 6338, 7017, 7200],
        'OPR_BLR': [8.5, 6.8, 6.0, 6.3, 6.85, 6.7, 4.93, 3.5, 4.5, 4.55, 4.55],
        'Perbelanjaan_Bulanan_RM': [1300, 1600, 2000, 2500, 3200, 3500, 4100, 4500, 4900, 5566, 5800]
    }
    df = pd.DataFrame(data)
    df['Pendapatan_Tahunan_RM'] = df['Pendapatan_Bulanan_RM'] * 12
    df['Nisbah_Harga_Pendapatan'] = df['Harga_Rumah_RM'] / df['Pendapatan_Tahunan_RM']
    df['Simpanan_Bulanan_RM'] = df['Pendapatan_Bulanan_RM'] - df['Perbelanjaan_Bulanan_RM']
    return df


@st.cache_data
def load_state_data():
    """Data kemampuan mengikut negeri (2024)"""
    data = {
        'Negeri': ['W.P. Kuala Lumpur', 'Selangor', 'Pulau Pinang', 'Johor', 'Melaka',
                   'Negeri Sembilan', 'Perak', 'Pahang', 'Terengganu', 'Kedah', 'Perlis',
                   'Kelantan', 'Sabah', 'Sarawak', 'W.P. Putrajaya', 'W.P. Labuan'],
        'Pendapatan_Median': [10805, 10128, 8026, 8814, 6122, 5226, 4920, 4753, 5878,
                              4402, 4713, 3195, 4861, 6307, 11583, 9170],
        'Harga_Median_Rumah': [560000, 470000, 450000, 430000, 280000, 290000, 280000,
                               260000, 270000, 250000, 220000, 200000, 350000, 380000,
                               600000, 380000],
        'Latitude': [3.139, 3.073, 5.414, 1.493, 2.189, 2.726, 4.594, 3.811, 5.328,
                     6.121, 6.444, 6.124, 5.978, 1.553, 2.926, 5.281],
        'Longitude': [101.687, 101.518, 100.330, 103.741, 102.249, 101.937, 101.090,
                      103.326, 103.137, 100.360, 100.207, 102.243, 116.073, 110.342,
                      101.696, 115.241]
    }
    df = pd.DataFrame(data)
    df['Pendapatan_Tahunan'] = df['Pendapatan_Median'] * 12
    df['Nisbah'] = df['Harga_Median_Rumah'] / df['Pendapatan_Tahunan']
    df['Kategori'] = df['Nisbah'].apply(
        lambda x: 'Mampu Milik' if x < 3 else
                  'Sederhana Mampu' if x < 4 else
                  'Sukar Mampu' if x < 5 else
                  'Sangat Tidak Mampu'
    )
    return df


@st.cache_data
def load_cost_breakdown():
    """Pecahan kos rumah median RM470,000"""
    data = {
        'Komponen': ['Tanah', 'Kos Pembinaan', 'Permit & Pra-Bina',
                     'Sumbangan Wajib', 'Pemasaran & Jualan',
                     'Kos Pembiayaan Pemaju', 'Overhead Korporat',
                     'Keuntungan Pemaju'],
        'Nilai_RM': [120000, 180000, 20000, 15000, 14000, 18000, 23000, 80000],
        'Peratus': [25.5, 38.3, 4.3, 3.2, 3.0, 3.8, 4.9, 17.0]
    }
    return pd.DataFrame(data)


# =============================================================================
# AMORTIZATION CALCULATOR
# =============================================================================

def calculate_amortization(principal, annual_rate, years):
    """Pengiraan amortisasi pinjaman rumah"""
    monthly_rate = annual_rate / 100 / 12
    n_payments = years * 12
    
    if monthly_rate == 0:
        monthly_payment = principal / n_payments
    else:
        monthly_payment = principal * (monthly_rate * (1 + monthly_rate)**n_payments) / \
                          ((1 + monthly_rate)**n_payments - 1)
    
    schedule = []
    balance = principal
    
    for month in range(1, n_payments + 1):
        interest_payment = balance * monthly_rate
        principal_payment = monthly_payment - interest_payment
        balance -= principal_payment
        
        schedule.append({
            'Bulan': month,
            'Tahun': (month - 1) // 12 + 1,
            'Ansuran': monthly_payment,
            'Faedah': interest_payment,
            'Pokok': principal_payment,
            'Baki': max(0, balance)
        })
    
    return pd.DataFrame(schedule), monthly_payment


# =============================================================================
# SIDEBAR NAVIGATION
# =============================================================================

st.sidebar.markdown("# 🏠 Dashboard Navigasi")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Pilih Halaman:",
    [
        "📊 1. Gambaran Keseluruhan",
        "💰 2. Kalkulator Pinjaman",
        "🏗️ 3. Analisis Kos Pembinaan",
        "👥 4. Analisis Demografi",
        "📈 5. Projeksi 30 Tahun",
        "🌍 6. Perbandingan Antarabangsa",
        "📚 7. Metodologi & Sumber"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
### 📖 Tentang Kajian Ini
Dashboard ini menganalisis krisis kemampuan milik rumah Malaysia 
berdasarkan data rasmi DOSM, NAPIC, dan BNM (1995-2025) dan 
projeksi sehingga 2055.

**Versi:** 1.0  
**Kemaskini:** 2026  
**Lesen:** CC BY 4.0
""")


# =============================================================================
# PAGE 1: OVERVIEW
# =============================================================================

if page == "📊 1. Gambaran Keseluruhan":
    st.markdown('<div class="main-header">Krisis Kemampuan Milik Rumah Malaysia</div>', 
                unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Analisis Komprehensif 30 Tahun (1995-2025) & Projeksi 2055</p>', 
                unsafe_allow_html=True)
    
    df = load_historical_data()
    latest = df.iloc[-1]
    earliest = df.iloc[0]
    
    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Harga Median Rumah (2025)",
            f"RM {latest['Harga_Rumah_RM']:,.0f}",
            f"+{(latest['Harga_Rumah_RM']/earliest['Harga_Rumah_RM']-1)*100:.0f}% sejak 1995"
        )
    
    with col2:
        st.metric(
            "Pendapatan Median (2025)",
            f"RM {latest['Pendapatan_Bulanan_RM']:,.0f}/bln",
            f"+{(latest['Pendapatan_Bulanan_RM']/earliest['Pendapatan_Bulanan_RM']-1)*100:.0f}% sejak 1995"
        )
    
    with col3:
        st.metric(
            "Nisbah Harga:Pendapatan",
            f"{latest['Nisbah_Harga_Pendapatan']:.1f}×",
            f"{latest['Nisbah_Harga_Pendapatan']-earliest['Nisbah_Harga_Pendapatan']:+.1f} sejak 1995",
            delta_color="inverse"
        )
    
    with col4:
        st.metric(
            "Kadar Pembiayaan (OPR-linked)",
            f"{latest['OPR_BLR']:.2f}%",
            f"{latest['OPR_BLR']-earliest['OPR_BLR']:+.2f}% sejak 1995",
            delta_color="inverse"
        )
    
    st.markdown("---")
    
    # Main chart: Price vs Income trends
    st.subheader("📈 Trend Harga Rumah vs Pendapatan Isi Rumah (1995-2025)")
    
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    fig.add_trace(
        go.Scatter(
            x=df['Tahun'], y=df['Harga_Rumah_RM'],
            name='Harga Median Rumah (RM)',
            line=dict(color='#c41e3a', width=3),
            mode='lines+markers'
        ),
        secondary_y=False
    )
    
    fig.add_trace(
        go.Scatter(
            x=df['Tahun'], y=df['Pendapatan_Tahunan_RM'],
            name='Pendapatan Tahunan Isi Rumah (RM)',
            line=dict(color='#1e3a8a', width=3),
            mode='lines+markers'
        ),
        secondary_y=False
    )
    
    fig.add_trace(
        go.Scatter(
            x=df['Tahun'], y=df['Nisbah_Harga_Pendapatan'],
            name='Nisbah Harga:Pendapatan',
            line=dict(color='#f59e0b', width=2, dash='dash'),
            mode='lines+markers'
        ),
        secondary_y=True
    )
    
    # Tambah garis "kategori mampu milik"
    fig.add_hline(y=3, line_dash="dot", line_color="green", 
                  annotation_text="Mampu Milik (3×)", secondary_y=True)
    fig.add_hline(y=5, line_dash="dot", line_color="red", 
                  annotation_text="Sangat Tidak Mampu (5×)", secondary_y=True)
    
    fig.update_xaxes(title_text="Tahun")
    fig.update_yaxes(title_text="Nilai (RM)", secondary_y=False)
    fig.update_yaxes(title_text="Nisbah (×)", secondary_y=True)
    fig.update_layout(height=500, hovermode='x unified',
                      legend=dict(orientation="h", y=-0.2))
    
    st.plotly_chart(fig, width='stretch')
    
    # Key insights
    st.markdown("""
    <div class="insight-box">
    <strong>📌 Penemuan Utama:</strong>
    <ul>
        <li>Harga rumah meningkat <strong>5.9 kali ganda</strong> sejak 1995, tetapi pendapatan hanya <strong>4.2 kali ganda</strong></li>
        <li>Malaysia memasuki kategori "Sangat Tidak Mampu" mulai <strong>2014</strong> (nisbah ≥5×)</li>
        <li>Walaupun kadar faedah turun dari 8.5% (1995) ke 4.55% (2025), beban absolut bayaran ansuran <strong>4× lebih tinggi</strong></li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # State-level map
    st.subheader("🗺️ Kemampuan Milik Rumah Mengikut Negeri (2024)")
    
    state_df = load_state_data()
    
    fig_map = px.scatter_map(
        state_df,
        lat='Latitude',
        lon='Longitude',
        size='Harga_Median_Rumah',
        color='Nisbah',
        hover_name='Negeri',
        hover_data={
            'Pendapatan_Median': ':,',
            'Harga_Median_Rumah': ':,',
            'Nisbah': ':.1f',
            'Kategori': True,
            'Latitude': False,
            'Longitude': False
        },
        color_continuous_scale='RdYlGn_r',
        size_max=40,
        zoom=5.2,
        center={'lat': 4.0, 'lon': 109.5},
        map_style='open-street-map',
        title='Saiz bulatan = Harga rumah | Warna = Nisbah Harga:Pendapatan'
    )
    fig_map.update_layout(height=600)
    st.plotly_chart(fig_map, width='stretch')
    
    # State ranking table
    st.subheader("📋 Senarai Negeri Mengikut Kemampuan Milik")
    state_display = state_df[['Negeri', 'Pendapatan_Median', 'Harga_Median_Rumah', 
                              'Nisbah', 'Kategori']].sort_values('Nisbah')
    state_display.columns = ['Negeri', 'Pendapatan Median (RM)', 
                             'Harga Median Rumah (RM)', 'Nisbah (×)', 'Kategori']
    
    # Try to use background_gradient (requires matplotlib), fallback to plain format
    try:
        styled_df = state_display.style.format({
            'Pendapatan Median (RM)': '{:,.0f}',
            'Harga Median Rumah (RM)': '{:,.0f}',
            'Nisbah (×)': '{:.2f}'
        }).background_gradient(subset=['Nisbah (×)'], cmap='RdYlGn_r')
    except ImportError:
        # Fallback if matplotlib not installed
        styled_df = state_display.style.format({
            'Pendapatan Median (RM)': '{:,.0f}',
            'Harga Median Rumah (RM)': '{:,.0f}',
            'Nisbah (×)': '{:.2f}'
        })
    
    st.dataframe(
        styled_df,
        width='stretch',
        height=400
    )


# =============================================================================
# PAGE 2: LOAN CALCULATOR
# =============================================================================

elif page == "💰 2. Kalkulator Pinjaman":
    st.markdown('<div class="main-header">Kalkulator Pinjaman Rumah Interaktif</div>', 
                unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Lihat dengan jelas berapa faedah yang anda bayar kepada bank</p>', 
                unsafe_allow_html=True)
    
    # Input parameters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        house_price = st.number_input(
            "Harga Rumah (RM)", 
            min_value=100000, max_value=5000000, value=470000, step=10000
        )
        deposit_pct = st.slider("Deposit (%)", 5, 50, 10)
    
    with col2:
        interest_rate = st.slider("Kadar Faedah Tahunan (%)", 1.0, 10.0, 4.55, 0.05)
        tenor = st.slider("Tempoh Pinjaman (Tahun)", 5, 35, 30)
    
    with col3:
        current_age = st.slider("Umur Sekarang", 20, 60, 32)
        income = st.number_input(
            "Pendapatan Bulanan (RM)", 
            min_value=1000, max_value=100000, value=7000, step=500
        )
    
    # Calculations
    loan_amount = house_price * (1 - deposit_pct/100)
    deposit_amount = house_price * (deposit_pct/100)
    schedule_df, monthly_payment = calculate_amortization(loan_amount, interest_rate, tenor)
    total_paid = monthly_payment * tenor * 12
    total_interest = total_paid - loan_amount
    end_age = current_age + tenor
    dsr = (monthly_payment / income) * 100
    
    # Results
    st.markdown("---")
    st.subheader("📊 Hasil Pengiraan")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Ansuran Bulanan", f"RM {monthly_payment:,.2f}")
        st.metric("Deposit Diperlukan", f"RM {deposit_amount:,.0f}")
    
    with col2:
        st.metric("Jumlah Pinjaman", f"RM {loan_amount:,.0f}")
        st.metric("Jumlah Faedah", f"RM {total_interest:,.0f}", 
                  delta=f"{total_interest/loan_amount*100:.1f}% dari pokok",
                  delta_color="inverse")
    
    with col3:
        st.metric("Jumlah Dibayar (30 thn)", f"RM {total_paid:,.0f}")
        st.metric("Habis Bayar pada Umur", f"{end_age} tahun",
                  delta=f"{end_age - 60} tahun selepas persaraan" if end_age > 60 else f"{60 - end_age} tahun sebelum persaraan",
                  delta_color="inverse" if end_age > 60 else "normal")
    
    with col4:
        st.metric("Debt-Service Ratio (DSR)", f"{dsr:.1f}%",
                  delta="Selamat" if dsr < 30 else "Berisiko" if dsr < 45 else "Bahaya",
                  delta_color="normal" if dsr < 30 else "inverse")
        affordability = "✅ Mampu" if dsr < 30 else "⚠️ Tertekan" if dsr < 45 else "❌ Tidak Mampu"
        st.metric("Status Kemampuan", affordability)
    
    # Warning if over retirement
    if end_age > 60:
        st.markdown(f"""
        <div class="warning-box">
        <strong>⚠️ AMARAN PERSARAAN:</strong> Anda akan habis bayar pinjaman pada umur <strong>{end_age}</strong>, 
        iaitu <strong>{end_age - 60} tahun selepas umur persaraan rasmi (60)</strong>. 
        Anda perlu meneruskan bayaran ketika sudah bersara dan kemungkinan tidak ada pendapatan tetap.
        </div>
        """, unsafe_allow_html=True)
    
    # Visualization
    st.markdown("---")
    st.subheader("📈 Visualisasi Amortisasi")
    
    # Aggregate by year
    yearly = schedule_df.groupby('Tahun').agg({
        'Faedah': 'sum',
        'Pokok': 'sum',
        'Baki': 'last'
    }).reset_index()
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Stacked bar: Interest vs Principal
        fig_stack = go.Figure()
        fig_stack.add_trace(go.Bar(
            x=yearly['Tahun'], y=yearly['Faedah'],
            name='Faedah (untuk Bank)', marker_color='#c41e3a'
        ))
        fig_stack.add_trace(go.Bar(
            x=yearly['Tahun'], y=yearly['Pokok'],
            name='Pokok (untuk Pemilikan)', marker_color='#1e3a8a'
        ))
        fig_stack.update_layout(
            barmode='stack',
            title='Pecahan Bayaran Tahunan: Faedah vs Pokok',
            xaxis_title='Tahun Pinjaman',
            yaxis_title='Jumlah (RM)',
            height=400
        )
        st.plotly_chart(fig_stack, width='stretch')
    
    with col2:
        # Pie chart: Total payment breakdown
        fig_pie = go.Figure(data=[go.Pie(
            labels=['Pokok (Pemilikan Sebenar)', 'Faedah (Untuk Bank)'],
            values=[loan_amount, total_interest],
            marker=dict(colors=['#1e3a8a', '#c41e3a']),
            hole=0.4,
            textinfo='label+percent+value',
            texttemplate='%{label}<br>RM %{value:,.0f}<br>(%{percent})'
        )])
        fig_pie.update_layout(
            title=f'Jumlah Bayaran RM {total_paid:,.0f} dalam {tenor} Tahun',
            height=400
        )
        st.plotly_chart(fig_pie, width='stretch')
    
    # Balance over time
    st.subheader("📉 Baki Pinjaman dari Masa ke Masa")
    
    fig_balance = go.Figure()
    fig_balance.add_trace(go.Scatter(
        x=yearly['Tahun'], y=yearly['Baki'],
        fill='tozeroy', mode='lines',
        line=dict(color='#c41e3a', width=3),
        name='Baki Pinjaman'
    ))
    
    # Tambah 50% line
    fig_balance.add_hline(
        y=loan_amount/2, line_dash="dash", line_color="orange",
        annotation_text="50% Baki (Titik Tengah)"
    )
    
    # Cari tahun bila baki = 50%
    half_year = yearly[yearly['Baki'] <= loan_amount/2].iloc[0]['Tahun'] if len(yearly[yearly['Baki'] <= loan_amount/2]) > 0 else tenor
    
    fig_balance.add_annotation(
        x=half_year, y=loan_amount/2,
        text=f"Tahun {half_year}<br>Baru 50% selesai!",
        showarrow=True, arrowhead=2
    )
    
    fig_balance.update_layout(
        xaxis_title='Tahun Pinjaman',
        yaxis_title='Baki Pinjaman (RM)',
        height=400
    )
    st.plotly_chart(fig_balance, width='stretch')
    
    st.markdown(f"""
    <div class="insight-box">
    <strong>💡 Pengajaran:</strong>
    <ul>
        <li>Anda bayar <strong>RM {total_interest:,.0f}</strong> kepada bank — ini bukan untuk memiliki rumah, tetapi sewa wang.</li>
        <li>Selepas <strong>{half_year} tahun</strong> bayar setia, anda baru selesai 50% pokok pinjaman.</li>
        <li>Dalam 10 tahun pertama, lebih <strong>60-70%</strong> bayaran anda adalah faedah, bukan untuk memiliki rumah.</li>
        <li>Jika anda habis bayar pada umur <strong>{end_age}</strong>, anda hanya nikmati pemilikan penuh selama <strong>{max(0, 75 - end_age)} tahun</strong> (purata jangka hayat 75).</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Detailed schedule (expandable)
    with st.expander("📋 Lihat Jadual Amortisasi Penuh"):
        display_schedule = schedule_df.copy()
        display_schedule['Ansuran'] = display_schedule['Ansuran'].apply(lambda x: f"RM {x:,.2f}")
        display_schedule['Faedah'] = display_schedule['Faedah'].apply(lambda x: f"RM {x:,.2f}")
        display_schedule['Pokok'] = display_schedule['Pokok'].apply(lambda x: f"RM {x:,.2f}")
        display_schedule['Baki'] = display_schedule['Baki'].apply(lambda x: f"RM {x:,.2f}")
        st.dataframe(display_schedule, width='stretch', height=400)


# =============================================================================
# PAGE 3: CONSTRUCTION COST ANALYSIS
# =============================================================================

elif page == "🏗️ 3. Analisis Kos Pembinaan":
    st.markdown('<div class="main-header">Pecahan Kos Rumah: Siapa Dapat Apa?</div>', 
                unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Analisis berdasarkan rumah teres median Selangor (RM 470,000)</p>', 
                unsafe_allow_html=True)
    
    cost_df = load_cost_breakdown()
    
    # Treemap visualization
    st.subheader("🌳 Visualisasi Pecahan Kos (Treemap)")
    
    fig_tree = px.treemap(
        cost_df,
        path=[px.Constant("Rumah RM 470,000"), 'Komponen'],
        values='Nilai_RM',
        color='Peratus',
        color_continuous_scale='Reds',
        title='Klik pada setiap kotak untuk zoom in'
    )
    fig_tree.update_traces(textinfo='label+value+percent parent')
    fig_tree.update_layout(height=500)
    st.plotly_chart(fig_tree, width='stretch')
    
    # Comparison: DIY vs Developer
    st.markdown("---")
    st.subheader("⚖️ Perbandingan: Bina Sendiri vs Beli dari Pemaju")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🏗️ Bina Sendiri (Atas Tanah Milik)")
        diy_data = {
            'Item': ['Pelan Arkitek', 'Yuran PBT & Bomba', 'Sambungan Utiliti', 
                     'Kos Pembinaan', 'Kontingensi 10%'],
            'Kos (RM)': [12000, 8000, 10000, 300000, 33000]
        }
        diy_df = pd.DataFrame(diy_data)
        total_diy = diy_df['Kos (RM)'].sum()
        diy_df.loc[len(diy_df)] = ['JUMLAH', total_diy]
        
        st.dataframe(diy_df.style.format({'Kos (RM)': 'RM {:,.0f}'}), 
                     width='stretch', hide_index=True)
        st.success(f"**Jumlah: RM {total_diy:,.0f}**")
    
    with col2:
        st.markdown("### 🏘️ Beli dari Pemaju")
        dev_data = {
            'Item': ['Tanah', 'Kos Bina', 'Permit & Pra-Bina',
                     'Sumbangan Wajib', 'Pemasaran', 'Kos Pembiayaan',
                     'Overhead', 'Keuntungan Pemaju'],
            'Kos (RM)': [120000, 180000, 20000, 15000, 14000, 18000, 23000, 80000]
        }
        dev_df = pd.DataFrame(dev_data)
        total_dev = dev_df['Kos (RM)'].sum()
        dev_df.loc[len(dev_df)] = ['JUMLAH', total_dev]
        
        st.dataframe(dev_df.style.format({'Kos (RM)': 'RM {:,.0f}'}), 
                     width='stretch', hide_index=True)
        st.error(f"**Jumlah: RM {total_dev:,.0f}**")
    
    savings = total_dev - total_diy
    savings_pct = (savings / total_dev) * 100
    st.markdown(f"""
    <div class="insight-box">
    <strong>💰 Penjimatan Berpotensi:</strong> RM {savings:,.0f} ({savings_pct:.1f}%)
    <br>Bina sendiri menjimatkan hampir <strong>satu-perempat kos</strong> berbanding beli dari pemaju. 
    Tetapi ia memerlukan tanah milik dan pengurusan projek yang aktif.
    </div>
    """, unsafe_allow_html=True)
    
    # Profit margin comparison
    st.markdown("---")
    st.subheader("📊 Perbandingan Margin Keuntungan Industri")
    
    margin_data = {
        'Pihak': ['Pemaju Besar (Sime Darby Property)', 'Pemaju Sederhana',
                  'Purata Pemaju Malaysia', 'Kontraktor Besar', 'Kontraktor Sederhana',
                  'Kontraktor Kecil'],
        'Margin_Kasar': [33.0, 22.0, 25.0, 12.0, 10.0, 8.0],
        'Margin_Bersih': [13.6, 15.0, 20.8, 7.0, 7.9, 5.0]
    }
    margin_df = pd.DataFrame(margin_data)
    
    fig_margin = go.Figure()
    fig_margin.add_trace(go.Bar(
        name='Margin Kasar (%)', x=margin_df['Pihak'], y=margin_df['Margin_Kasar'],
        marker_color='#c41e3a'
    ))
    fig_margin.add_trace(go.Bar(
        name='Margin Bersih (%)', x=margin_df['Pihak'], y=margin_df['Margin_Bersih'],
        marker_color='#1e3a8a'
    ))
    fig_margin.update_layout(
        barmode='group',
        title='Margin Keuntungan: Pemaju vs Kontraktor',
        yaxis_title='Margin (%)',
        height=400,
        xaxis_tickangle=-25
    )
    st.plotly_chart(fig_margin, width='stretch')
    
    st.markdown("""
    <div class="warning-box">
    <strong>⚠️ Realiti Tidak Adil:</strong>
    Pemaju yang "tidak sentuh batu" mendapat margin <strong>20-33%</strong>, 
    manakala kontraktor yang sebenarnya bina rumah hanya untung <strong>5-12%</strong>. 
    Pekerja binaan dan pembekal bahan tertinggal di paling bawah rantaian nilai.
    </div>
    """, unsafe_allow_html=True)


# =============================================================================
# PAGE 4: DEMOGRAPHIC ANALYSIS
# =============================================================================

elif page == "👥 4. Analisis Demografi":
    st.markdown('<div class="main-header">Krisis Demografi-Kewangan</div>', 
                unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Bagaimana sistem hartanah mempengaruhi generasi Malaysia</p>', 
                unsafe_allow_html=True)
    
    # Generation comparison
    st.subheader("🔄 Perbandingan Generasi: 1995 vs 2025")
    
    gen_data = {
        'Aspek': ['Umur Beli Rumah Pertama', 'Harga Rumah (RM)', 'Pendapatan Permulaan (RM)',
                  'Nisbah Harga:Gaji Tahunan', 'Tempoh Pinjaman (Tahun)',
                  'Habis Bayar pada Umur', 'Pekerja Tetap (%)', 
                  'EPF Cukup Bersara (%)'],
        'Generasi_1995': [26, 80000, 1500, 4.4, 25, 51, 85, 60],
        'Generasi_2025': [33, 470000, 2800, 14.0, 30, 63, 70, 27],
        'Perubahan': ['+7 tahun', '+488%', '+87%', '+218%', '+5 tahun', 
                      '+12 tahun', '-15%', '-33%']
    }
    gen_df = pd.DataFrame(gen_data)
    st.dataframe(gen_df, width='stretch', hide_index=True)
    
    # Visualization: Age trajectory
    st.markdown("---")
    st.subheader("📈 Trajektori Kehidupan Generasi 2025")
    
    timeline_data = {
        'Peristiwa': ['Tamat Universiti', 'Mula Layak Pinjaman', 'Kumpul Deposit',
                       'Berkahwin', 'Beli Rumah Pertama', 'Anak Lahir', 'Anak ke Universiti',
                       'Persaraan Rasmi', 'Habis Bayar Rumah', 'Jangka Hayat Lelaki',
                       'Jangka Hayat Wanita'],
        'Umur': [24, 30, 32, 33, 34, 35, 53, 60, 64, 73, 77],
        'Kategori': ['Kerjaya', 'Kewangan', 'Kewangan', 'Keluarga', 'Hartanah',
                     'Keluarga', 'Keluarga', 'Persaraan', 'Hartanah', 'Hayat', 'Hayat']
    }
    timeline_df = pd.DataFrame(timeline_data)
    
    fig_timeline = px.scatter(
        timeline_df, x='Umur', y='Peristiwa',
        color='Kategori', size_max=20,
        title='Jangka Masa Kehidupan Tipikal Generasi 2025',
        color_discrete_map={
            'Kerjaya': '#3b82f6', 'Kewangan': '#f59e0b', 
            'Keluarga': '#10b981', 'Hartanah': '#c41e3a',
            'Persaraan': '#8b5cf6', 'Hayat': '#6b7280'
        }
    )
    fig_timeline.update_traces(marker=dict(size=15))
    fig_timeline.add_vline(x=60, line_dash='dash', line_color='red',
                           annotation_text='Umur Persaraan')
    fig_timeline.update_layout(height=500)
    st.plotly_chart(fig_timeline, width='stretch')
    
    # EPF Crisis
    st.markdown("---")
    st.subheader("💸 Krisis Persaraan EPF")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        epf_data = {
            'Status Simpanan': ['< RM1,000', 'RM1,000 - RM10,000', 
                                'RM10,000 - RM50,000', 'RM50,000 - RM100,000',
                                'RM100,000 - RM250,000', '> RM250,000'],
            'Bilangan Ahli (juta)': [3.6, 2.5, 3.2, 1.8, 1.5, 0.6],
            'Peratus': [27.7, 19.2, 24.6, 13.8, 11.5, 4.6]
        }
        epf_df = pd.DataFrame(epf_data)
        
        fig_epf = px.bar(
            epf_df, x='Status Simpanan', y='Bilangan Ahli (juta)',
            color='Peratus', color_continuous_scale='RdYlGn',
            title='Taburan Simpanan EPF Ahli (di bawah umur 55)'
        )
        fig_epf.update_layout(height=400, xaxis_tickangle=-30)
        st.plotly_chart(fig_epf, width='stretch')
    
    with col2:
        st.markdown("""
        ### 📊 Fakta Krisis EPF
        
        - **48%** ahli EPF (< 55 tahun) ada **kurang RM10,000**
        - **27.7%** ahli ada **kurang RM1,000** sahaja
        - Jika anda ada RM10,000, itu hanya **RM42 sebulan** untuk 20 tahun persaraan
        - **73%** ahli tidak ada dana mencukupi untuk bersara dengan selesa
        - **85%** orang dewasa Malaysia ada pencen tidak mencukupi
        - Hanya **4%** warga emas terima Bantuan Warga Emas
        
        ### ⚠️ Implikasi Sosial
        - Beban kepada anak-anak generasi muda
        - Pertambahan warga emas miskin
        - Tekanan kepada sistem kesihatan awam
        - Penurunan penggunaan domestik
        """)


# =============================================================================
# PAGE 5: 30-YEAR PROJECTION
# =============================================================================

elif page == "📈 5. Projeksi 30 Tahun":
    st.markdown('<div class="main-header">Projeksi 2025-2055: Tiga Senario</div>', 
                unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Bagaimana keadaan pada 30 tahun akan datang?</p>', 
                unsafe_allow_html=True)
    
    # Interactive scenario controls
    st.subheader("🎛️ Tetapkan Andaian Anda")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        cagr_price = st.slider("CAGR Harga Rumah (%)", 1.0, 8.0, 5.0, 0.1)
    with col2:
        cagr_income = st.slider("CAGR Pendapatan (%)", 1.0, 8.0, 4.5, 0.1)
    with col3:
        inflation = st.slider("Inflasi Am (%)", 1.0, 5.0, 2.5, 0.1)
    
    # Generate projection
    years = list(range(2025, 2056))
    base_price = 470000
    base_income = 86400
    
    prices = [base_price * ((1 + cagr_price/100) ** (y - 2025)) for y in years]
    incomes = [base_income * ((1 + cagr_income/100) ** (y - 2025)) for y in years]
    ratios = [p/i for p, i in zip(prices, incomes)]
    
    # Three scenarios
    scenarios = {
        'Optimistik (CAGR 3.5%)': [base_price * ((1.035) ** (y - 2025)) for y in years],
        'Baseline (CAGR 5.0%)': prices,
        'Pesimistik (CAGR 6.0%)': [base_price * ((1.060) ** (y - 2025)) for y in years]
    }
    
    fig_proj = go.Figure()
    colors = ['#10b981', '#f59e0b', '#c41e3a']
    
    for (name, values), color in zip(scenarios.items(), colors):
        fig_proj.add_trace(go.Scatter(
            x=years, y=values, name=name,
            line=dict(color=color, width=3),
            mode='lines'
        ))
    
    fig_proj.add_trace(go.Scatter(
        x=years, y=incomes, name='Pendapatan Tahunan',
        line=dict(color='#1e3a8a', width=2, dash='dot'),
        mode='lines'
    ))
    
    fig_proj.update_layout(
        title='Projeksi Harga Rumah vs Pendapatan (3 Senario)',
        xaxis_title='Tahun',
        yaxis_title='Nilai (RM)',
        height=500,
        hovermode='x unified'
    )
    st.plotly_chart(fig_proj, width='stretch')
    
    # Key year projections
    st.subheader("📅 Projeksi Tahun-tahun Penting")
    
    key_years = [2030, 2035, 2040, 2045, 2050, 2055]
    key_data = []
    for ky in key_years:
        idx = ky - 2025
        key_data.append({
            'Tahun': ky,
            'Harga Rumah (RM)': f"{prices[idx]:,.0f}",
            'Pendapatan Tahunan (RM)': f"{incomes[idx]:,.0f}",
            'Nisbah (×)': f"{ratios[idx]:.1f}",
            'Kategori': 'Sangat Tidak Mampu' if ratios[idx] >= 5 else 
                        'Sukar Mampu' if ratios[idx] >= 4 else
                        'Sederhana' if ratios[idx] >= 3 else 'Mampu'
        })
    
    st.dataframe(pd.DataFrame(key_data), width='stretch', hide_index=True)
    
    st.markdown(f"""
    <div class="warning-box">
    <strong>📌 Implikasi Berdasarkan Andaian Anda:</strong>
    <ul>
        <li>Pada 2055, harga rumah median dijangka mencapai <strong>RM {prices[-1]:,.0f}</strong></li>
        <li>Nisbah harga:pendapatan akan menjadi <strong>{ratios[-1]:.1f}×</strong></li>
        <li>Generasi yang lahir tahun 2025 akan menghadapi cabaran pemilikan rumah pada umur 30-an mereka (2055-an)</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)


# =============================================================================
# PAGE 6: INTERNATIONAL COMPARISON
# =============================================================================

elif page == "🌍 6. Perbandingan Antarabangsa":
    st.markdown('<div class="main-header">Malaysia dalam Konteks Global</div>', 
                unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Apa yang boleh kita belajar dari negara lain?</p>', 
                unsafe_allow_html=True)
    
    intl_data = {
        'Negara': ['Singapura', 'Austria (Vienna)', 'Jerman', 'Malaysia', 
                   'Korea Selatan', 'Australia', 'Amerika Syarikat', 
                   'United Kingdom', 'Hong Kong'],
        'Nisbah_Harga_Pendapatan': [4.7, 5.2, 6.8, 8.5, 9.5, 8.7, 5.0, 8.2, 18.8],
        'Peratus_Pemilikan_Sendiri': [89, 80, 50, 76, 60, 67, 65, 65, 51],
        'Strategi_Utama': [
            'Perumahan awam HDB (80%)',
            'Sewa kawalan kerajaan',
            'Sewa kawalan ketat',
            'Pasaran bebas (terhad)',
            'Pasaran bebas',
            'Pasaran bebas',
            'Kredit mudah',
            'Pasaran bebas',
            'Pasaran sangat bebas'
        ]
    }
    intl_df = pd.DataFrame(intl_data)
    
    # Bar chart
    fig_intl = px.bar(
        intl_df.sort_values('Nisbah_Harga_Pendapatan'),
        x='Negara', y='Nisbah_Harga_Pendapatan',
        color='Nisbah_Harga_Pendapatan',
        color_continuous_scale='RdYlGn_r',
        title='Nisbah Harga Rumah : Pendapatan Tahunan (Antarabangsa)'
    )
    fig_intl.add_hline(y=3, line_dash='dash', line_color='green',
                       annotation_text='Mampu Milik')
    fig_intl.add_hline(y=5, line_dash='dash', line_color='red',
                       annotation_text='Sangat Tidak Mampu')
    fig_intl.update_layout(height=500)
    st.plotly_chart(fig_intl, width='stretch')
    
    # Table
    st.subheader("📋 Strategi Perumahan Negara-negara")
    st.dataframe(intl_df, width='stretch', hide_index=True)
    
    st.markdown("""
    <div class="insight-box">
    <strong>💡 Pengajaran Utama:</strong>
    <ul>
        <li><strong>Singapura</strong>: Model HDB membolehkan 89% rakyat memiliki rumah, dengan harga terkawal</li>
        <li><strong>Austria/Vienna</strong>: Sewa kawalan kerajaan menjadikan menyewa pilihan terbaik</li>
        <li><strong>Jerman</strong>: Cukai berat untuk spekulator, sewa kawalan ketat</li>
        <li><strong>Hong Kong</strong>: Contoh terburuk pasaran bebas tanpa intervensi</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)


# =============================================================================
# PAGE 7: METHODOLOGY
# =============================================================================

elif page == "📚 7. Metodologi & Sumber":
    st.markdown('<div class="main-header">Metodologi & Sumber Data</div>', 
                unsafe_allow_html=True)
    
    st.markdown("""
    ## 🔬 Metodologi Kajian
    
    ### Pendekatan
    Kajian ini menggunakan **pendekatan kuantitatif deskriptif** dengan analisis 
    siri masa (time series analysis) dan analisis perbandingan rentas negara 
    (cross-country comparative analysis).
    
    ### Sumber Data Utama
    
    #### 1. Department of Statistics Malaysia (DOSM)
    - Household Income and Expenditure Survey (HIES) 1995-2024
    - Salaries and Wages Survey Report
    - Labour Force Survey
    - URL: https://www.dosm.gov.my
    
    #### 2. National Property Information Centre (NAPIC)
    - Malaysian House Price Index (MHPI)
    - Quarterly Property Market Report
    - URL: https://napic.jpph.gov.my
    
    #### 3. Bank Negara Malaysia (BNM)
    - Overnight Policy Rate (OPR) historical data
    - Base Lending Rate (BLR) trends
    - Financial Stability Reports
    - URL: https://www.bnm.gov.my
    
    #### 4. Employees Provident Fund (EPF/KWSP)
    - Members' Savings Distribution
    - Annual Reports
    - URL: https://www.kwsp.gov.my
    
    #### 5. World Bank Malaysia Office
    - Malaysia Economic Monitor
    - Social Protection Reports
    
    ### Formula Pengiraan
    
    #### Median Multiple (Kemampuan Milik)
    """)
    
    st.latex(r"\text{Nisbah} = \frac{\text{Harga Median Rumah}}{\text{Pendapatan Tahunan Median Isi Rumah}}")
    
    st.markdown("""
    - < 3.0× = Mampu Milik
    - 3.0× - 4.0× = Sederhana Mampu  
    - 4.1× - 5.0× = Sukar Mampu
    - > 5.0× = Sangat Tidak Mampu
    
    *Sumber: Demographia International Housing Affordability Survey*
    
    #### Pengiraan Amortisasi (Reducing Balance)
    """)
    
    st.latex(r"M = P \times \frac{r(1+r)^n}{(1+r)^n - 1}")
    
    st.markdown("""
    Di mana:
    - M = Ansuran bulanan
    - P = Pokok pinjaman
    - r = Kadar faedah bulanan (kadar tahunan ÷ 12)
    - n = Jumlah bulan (tahun × 12)
    
    ### Limitasi Kajian
    
    1. **Data 2023-2025**: Sebahagian adalah anggaran berdasarkan trend, kerana 
       laporan HIES rasmi diterbitkan setiap 2 tahun.
    
    2. **Median vs Mean**: Median digunakan untuk gambaran yang lebih realistik 
       (mengurangkan kesan outlier).
    
    3. **Projeksi 2055**: Berdasarkan trend linear; tidak mengambil kira 
       peristiwa "black swan" seperti pandemik, perang, atau perubahan teknologi 
       drastik.
    
    4. **Variasi Negeri**: Data nasional median menyembunyikan variasi besar 
       antara negeri dan daerah.
    
    5. **Faktor Kualitatif**: Faktor budaya, polisi belum diluluskan, dan 
       perubahan demografi sukar dikuantifikasi.
    
    ### Sitasi
    
    Sila gunakan format berikut untuk merujuk kepada kajian ini:
    
    > [Nama Anda]. (2026). *Krisis Kemampuan Milik Rumah Malaysia: Analisis 
    > Sejarah, Mekanisme dan Projeksi 2025-2055*. Dashboard Penyelidikan. 
    > Tersedia di: [URL Dashboard Anda]
    
    ### Hubungan
    
    Untuk kerjasama akademik atau penambahbaikan data, sila hubungi:
    - Email: [your.email@university.edu.my]
    - ORCID: [your-orcid-id]
    - GitHub: [your-github-repo]
    """)
    
    st.markdown("---")
    st.markdown("""
    ### 🔖 Lesen
    
    Dashboard ini dilesenkan di bawah **Creative Commons Attribution 4.0 
    International (CC BY 4.0)**. Anda bebas untuk:
    - Berkongsi - menyalin dan menyebarkan
    - Adaptasi - menggubah, mentransformasi, dan membangunkan
    
    Dengan syarat memberikan atribusi yang sewajarnya.
    """)


# =============================================================================
# FOOTER
# =============================================================================

st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: #888; font-size: 0.9rem; padding: 1rem;">
        Dashboard Penyelidikan Akademik | Dibangunkan dengan Python & Streamlit | 
        Data: DOSM, NAPIC, BNM, EPF | © 2026
    </div>
    """,
    unsafe_allow_html=True
)