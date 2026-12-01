import io, os
from datetime import datetime
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.ticker import FuncFormatter
import streamlit as st


# ============================================================
# 1. KONFIGURASI APLIKASI
# ============================================================

st.set_page_config(
    page_title="Sampono | Sales Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Palet Modern Light (Clean SaaS Style)
BG_MAIN = "#FFFFFF"
BG_SIDEBAR = "#F8FAFC"
CARD_BG = "#FFFFFF"
BORDER = "#E2E8F0"
TEXT_MAIN = "#0F172A"
TEXT_MUTED = "#64748B"

MINT = "#34D399"
MINT_DARK = "#10B981"
PURPLE = "#8B5CF6"
CORAL = "#F87171"
AMBER = "#FBBF24"
BLUE_SOFT = "#60A5FA"
TEAL = "#2DD4BF"
PINK = "#F472B6"
INDIGO = "#818CF8"
SLATE = "#94A3B8"
GRID = "#F1F5F9"

PETA_WARNA = {
    "Xerjoff": MINT,
    "Profondo": PURPLE,
    "Forbidden Rose": CORAL,
    "Afnan 9pm Rebel": AMBER,
    "ORI Flame": BLUE_SOFT,
    "Black Opium": TEAL,
    "Baccarat": PINK,
    "Romantik Wish": INDIGO,
    "Scandalous": MINT_DARK,
    "Pink Chiffon": SLATE,
}

FONT = next(
    (
        f.name
        for f in fm.fontManager.ttflist
        if f.name in ["Inter", "Arial", "Liberation Sans", "DejaVu Sans"]
    ),
    "DejaVu Sans"
)

plt.rcParams.update({
    "font.family": FONT,
    "figure.facecolor": CARD_BG,
    "axes.facecolor": CARD_BG,
    "axes.edgecolor": BORDER,
    "axes.labelcolor": TEXT_MUTED,
    "axes.titlecolor": TEXT_MAIN,
    "xtick.color": TEXT_MUTED,
    "ytick.color": TEXT_MUTED,
    "text.color": TEXT_MAIN,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.spines.bottom": True,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "axes.axisbelow": True,
    "grid.color": GRID,
    "grid.linewidth": 1.0,
    "savefig.facecolor": CARD_BG,
})


# ============================================================
# 2. CUSTOM CSS - MODERN LIGHT SAAS
# ============================================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .stApp {
        background-color: #FFFFFF;
        color: #0F172A;
    }

    /* Buat header bawaan transparan agar tidak menutupi judul */
    [data-testid="stHeader"] {
        background: transparent;
        pointer-events: none;
    }
    [data-testid="stHeader"] * {
        pointer-events: auto;
    }

    /* Ruang atas yang cukup agar judul halaman terlihat penuh */
    .block-container {
        padding-top: 3.4rem !important;
        padding-bottom: 3rem;
        max-width: 1440px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #F8FAFC;
        border-right: 1px solid #E2E8F0;
    }

    [data-testid="stSidebar"] * {
        color: #334155;
    }

    [data-testid="stSidebar"] .stRadio label {
        padding: 6px 4px;
        font-size: 14px;
        font-weight: 500;
    }

    /* Tipografi */
    h1, h2, h3, h4 {
        color: #0F172A !important;
        letter-spacing: -0.4px;
    }

    .greeting-title {
        font-size: 28px;
        font-weight: 700;
        color: #0F172A;
        line-height: 1.2;
        margin-bottom: 4px;
        letter-spacing: -0.5px;
    }

    .greeting-sub {
        font-size: 14px;
        color: #64748B;
        margin-bottom: 22px;
    }

    /* Kartu KPI */
    .kpi-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 16px 18px;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
        height: 100%;
    }

    .kpi-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 13px;
        font-weight: 500;
        color: #475569;
        margin-bottom: 10px;
    }

    .kpi-info-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 16px;
        height: 16px;
        border-radius: 50%;
        border: 1px solid #CBD5E1;
        color: #94A3B8;
        font-size: 10px;
        flex-shrink: 0;
    }

    .kpi-value {
        font-size: clamp(18px, 1.55vw, 22px);
        font-weight: 700;
        color: #0F172A;
        letter-spacing: -0.5px;
        margin-bottom: 10px;
        white-space: nowrap;
    }

    .kpi-footer {
        display: flex;
        align-items: center;
        gap: 6px;
        font-size: 12px;
        color: #64748B;
    }

    .badge-up {
        background: #DCFCE7;
        color: #15803D;
        padding: 2px 7px;
        border-radius: 6px;
        font-weight: 600;
        font-size: 11px;
    }

    .badge-neutral {
        background: #F1F5F9;
        color: #475569;
        padding: 2px 7px;
        border-radius: 6px;
        font-weight: 600;
        font-size: 11px;
    }

    .top-bar-pill {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 10px;
        padding: 7px 14px;
        font-size: 13px;
        color: #475569;
        margin-bottom: 16px;
    }

    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        padding: 18px 20px;
        border-radius: 14px;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
    }

    [data-testid="stMetricLabel"] {
        color: #475569 !important;
        font-size: 13px;
        font-weight: 500;
    }

    [data-testid="stMetricValue"] {
        color: #0F172A !important;
        font-size: 22px;
        font-weight: 700;
    }

    div.stButton > button {
        border-radius: 10px;
        border: 1px solid #E2E8F0;
        background: #FFFFFF;
        color: #0F172A;
        font-weight: 500;
        font-size: 13px;
    }

    div.stButton > button:hover {
        border-color: #CBD5E1;
        background: #F8FAFC;
    }

    div[data-baseweb="select"] > div {
        background: #FFFFFF;
        border-color: #E2E8F0;
        border-radius: 10px;
    }

    hr {
        border-color: #F1F5F9;
        margin: 1.2rem 0;
    }

    footer {
        visibility: hidden;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. KONSTANTA
# ============================================================

HARI = [
    "Senin", "Selasa", "Rabu", "Kamis",
    "Jumat", "Sabtu", "Minggu"
]

MAP_BULAN_ID = {
    1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr",
    5: "Mei", 6: "Jun", 7: "Jul", 8: "Agu",
    9: "Sep", 10: "Okt", 11: "Nov", 12: "Des"
}

URUT_BULAN = [
    "Jan", "Feb", "Mar", "Apr", "Mei",
    "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"
]

WAJIB_CIK = {
    "id_transaksi",
    "tanggal",
    "produk",
    "qty",
    "harga_satuan",
    "diskon",
    "total",
}

DEF_CIK = [
    "dataset_penjualan_parfum_cikarang.csv",
    "transaksi_sampono_jan_agu_2026.csv"
]

DEF_CMH = [
    "cimahi_harian.csv",
    "cimahi_harian_template.csv"
]

HAL = [
    "⊞  Overview",
    "☰  Produk",
    "◷  Waktu & Distribusi",
    "⌖  Cikarang vs Cimahi",
]


# ============================================================
# 4. FORMAT ANGKA DAN UTILITAS
# ============================================================

def rb(v):
    if pd.isna(v):
        return "-"
    return f"{v:,.0f}".replace(",", ".")


def rp(v):
    if pd.isna(v):
        return "Rp-"
    return "Rp" + rb(v)


def rbfmt(v, _):
    if v >= 1_000_000:
        return f"{v/1_000_000:.0f}Jt"
    if v >= 1_000:
        return f"{v/1_000:.0f}K"
    return rb(v)


def rupiah_formatter():
    return FuncFormatter(rbfmt)


def judul(ax, t, subtitle=None):
    ax.set_title(
        t,
        loc="left",
        fontsize=14,
        fontweight="bold",
        color=TEXT_MAIN,
        pad=24 if subtitle else 12
    )

    if subtitle:
        ax.text(
            0,
            1.035,
            subtitle,
            transform=ax.transAxes,
            fontsize=9.5,
            color=TEXT_MUTED
        )


def tampil(fig):
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


def tidak_ada_data(ax, pesan=None):
    ax.clear()
    ax.set_facecolor(CARD_BG)
    ax.axis("off")

    ax.text(
        0.5,
        0.5,
        pesan or "Tidak ada data untuk kombinasi ini.",
        ha="center",
        va="center",
        fontsize=11,
        color=TEXT_MUTED,
        transform=ax.transAxes
    )


def baca_csv(isi):
    error = None
    for encoding in ["utf-8-sig", "utf-8", "latin-1"]:
        try:
            return pd.read_csv(io.BytesIO(isi), encoding=encoding)
        except Exception as e:
            error = e
    raise ValueError(f"CSV tidak dapat dibaca: {error}")


# ============================================================
# 5. PEMBERSIHAN DAN VALIDASI DATA
# ============================================================

@st.cache_data(show_spinner=False)
def bersihkan_cikarang(isi: bytes):
    raw = baca_csv(isi)
    raw.columns = raw.columns.astype(str).str.strip()

    kurang = WAJIB_CIK - set(raw.columns)
    if kurang:
        raise ValueError(f"Kolom wajib belum tersedia: {sorted(kurang)}")

    d = raw.copy()
    d["id_transaksi"] = d["id_transaksi"].astype("string").str.strip().replace("", pd.NA)
    d["tanggal"] = pd.to_datetime(d["tanggal"], errors="coerce")

    for c in ["qty", "harga_satuan", "diskon", "total", "cash_of_hand", "non_tunai"]:
        if c in d.columns:
            d[c] = pd.to_numeric(d[c], errors="coerce")
        else:
            d[c] = 0.0

    d["produk"] = d["produk"].astype("string").str.strip()

    # Ekstrak bulan & hari dari tanggal secara otomatis
    bulan_ada = [
        MAP_BULAN_ID[m]
        for m in sorted(d["tanggal"].dropna().dt.month.unique())
    ]

    d["bulan_nama"] = pd.Categorical(
        d["tanggal"].dt.month.map(MAP_BULAN_ID),
        categories=bulan_ada,
        ordered=True
    )

    d["hari"] = pd.Categorical(
        d["tanggal"].dt.dayofweek.map(dict(enumerate(HARI))),
        categories=HARI,
        ordered=True
    )

    return d


@st.cache_data(show_spinner=False)
def bersihkan_cimahi(isi: bytes):
    c = baca_csv(isi)
    c.columns = c.columns.astype(str).str.strip()

    wajib = {"tanggal", "total_harian"}
    kurang = wajib - set(c.columns)
    if kurang:
        raise ValueError(f"Kolom wajib Cimahi belum tersedia: {sorted(kurang)}")

    c["tanggal"] = pd.to_datetime(c["tanggal"], errors="coerce")
    c["total_harian"] = pd.to_numeric(c["total_harian"], errors="coerce")
    c["bulan_nama"] = c["tanggal"].dt.month.map(MAP_BULAN_ID)

    if "catatan_keraguan" not in c.columns:
        c["catatan_keraguan"] = np.nan

    return c


def baca_sumber(unggahan, default):
    if unggahan is not None:
        return unggahan.getvalue()

    daftar = [default] if isinstance(default, str) else default
    for p in daftar:
        if os.path.exists(p):
            with open(p, "rb") as f:
                return f.read()
    return None


# ============================================================
# 6. METRIK UTAMA
# ============================================================

def ukuran(d):
    pendapatan = d["total"].sum(min_count=1)
    if pd.isna(pendapatan):
        pendapatan = 0

    unit = d["qty"].sum(min_count=1)
    if pd.isna(unit):
        unit = 0

    transaksi = d["id_transaksi"].nunique()
    rata = pendapatan / transaksi if transaksi > 0 else np.nan

    return {
        "Total Pendapatan": pendapatan,
        "Total Unit Terjual": unit,
        "Jumlah Transaksi": transaksi,
        "Rata-rata Nilai Transaksi": rata,
        "Cash": d["cash_of_hand"].sum(),
        "Non Tunai": d["non_tunai"].sum(),
    }


# ============================================================
# 7. FUNGSI GRAFIK (CLEAN SAAS STYLE)
# ============================================================

def g_tren_bar(d, ax, daftar_bulan):
    b = (
        d.groupby("bulan_nama", observed=True)["total"]
        .sum()
        .reindex(daftar_bulan)
        .dropna()
    )

    if b.empty:
        tidak_ada_data(ax)
        return b

    x = np.arange(len(b))
    bars = ax.bar(
        x,
        b.values,
        color=MINT,
        width=0.42,
        edgecolor="none",
        zorder=3
    )

    idx_max = int(np.argmax(b.values))
    bars[idx_max].set_color(MINT_DARK)

    for i, (bar, v) in enumerate(zip(bars, b.values)):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            v + max(b.max() * 0.02, 1),
            rbfmt(v, None),
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="600",
            color=TEXT_MAIN if i == idx_max else TEXT_MUTED
        )

    ax.set_xticks(x)
    ax.set_xticklabels(b.index.astype(str), fontsize=10)
    ax.yaxis.set_major_formatter(rupiah_formatter())
    ax.set_ylim(bottom=0, top=max(b.max() * 1.22, 1))
    ax.spines["bottom"].set_color(BORDER)

    periode_teks = f"{daftar_bulan[0]}–{daftar_bulan[-1]} 2026" if len(daftar_bulan) > 1 else f"{daftar_bulan[0]} 2026"
    judul(
        ax,
        "Pendapatan Bulanan",
        f"Performa penjualan Cikarang · {periode_teks}"
    )
    return b


def g_donut_produk(d, ax):
    s = (
        d.groupby("produk", observed=True)["total"]
        .sum()
        .sort_values(ascending=False)
        .dropna()
    )

    if s.empty:
        tidak_ada_data(ax)
        return s

    # Ambil 5 teratas + gabungkan sisanya ke "Lainnya" agar donut tetap rapi
    if len(s) > 5:
        top5 = s.iloc[:5]
        lainnya = pd.Series({"Lainnya": s.iloc[5:].sum()})
        s_plot = pd.concat([top5, lainnya])
    else:
        s_plot = s

    warna = [PETA_WARNA.get(v, SLATE) for v in s_plot.index]
    total = s_plot.sum()

    wedges, _ = ax.pie(
        s_plot.values,
        colors=warna,
        startangle=90,
        counterclock=False,
        wedgeprops=dict(width=0.38, edgecolor=CARD_BG, linewidth=2.5)
    )

    ax.text(
        0, 0.06, "Total",
        ha="center", va="center",
        fontsize=9, color=TEXT_MUTED
    )
    ax.text(
        0, -0.12, rbfmt(total, None),
        ha="center", va="center",
        fontsize=12, fontweight="bold", color=TEXT_MAIN
    )

    legend_labels = [
        f"{idx} ({val/total*100:.0f}%)"
        for idx, val in zip(s_plot.index, s_plot.values)
    ]
    ax.legend(
        wedges,
        legend_labels,
        loc="center left",
        bbox_to_anchor=(0.92, 0.5),
        frameon=False,
        fontsize=8.8,
        labelcolor=TEXT_MAIN
    )

    judul(ax, "Kontribusi Produk", "Top 5 parfum & kategori lainnya")
    return s


def g_batang(d, ax, metrik="total"):
    s = (
        d.groupby("produk", observed=True)[metrik]
        .sum()
        .sort_values(ascending=True)
        .dropna()
    )

    if s.empty:
        tidak_ada_data(ax)
        return s

    warna = [PETA_WARNA.get(v, BLUE_SOFT) for v in s.index]

    bars = ax.barh(
        s.index.astype(str),
        s.values,
        color=warna,
        height=0.58,
        edgecolor="none"
    )

    offset = max(s.max() * 0.015, 0.1)

    for bar, v in zip(bars, s.values):
        ax.text(
            v + offset,
            bar.get_y() + bar.get_height() / 2,
            rp(v) if metrik == "total" else f"{rb(v)} unit",
            ha="left",
            va="center",
            fontsize=8.8,
            fontweight="600",
            color=TEXT_MAIN
        )

    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True, color=GRID)
    ax.set_xlim(right=s.max() * 1.18)

    if metrik == "total":
        ax.xaxis.set_major_formatter(rupiah_formatter())
        ax.set_xlabel("Pendapatan (Rp)")
        nama = "pendapatan"
    else:
        ax.set_xlabel("Jumlah Unit")
        nama = "unit terjual"

    ax.spines["bottom"].set_color(BORDER)

    judul(
        ax,
        f"Peringkat Produk berdasarkan {nama.title()}",
        "Performa seluruh 10 varian parfum"
    )
    return s.sort_values(ascending=False)


def g_hist(d, ax):
    data = d["total"].dropna()
    if data.empty:
        tidak_ada_data(ax)
        return

    p99 = data.quantile(0.99)
    clipped = data.clip(upper=p99)

    ax.hist(
        clipped,
        bins=20,
        color=PURPLE,
        edgecolor=CARD_BG,
        alpha=0.9
    )

    ax.xaxis.set_major_formatter(rupiah_formatter())
    ax.set_xlabel("Total Bayar per Transaksi (Rp)")
    ax.set_ylabel("Jumlah Transaksi")
    ax.spines["bottom"].set_color(BORDER)

    judul(
        ax,
        "Distribusi Nilai Transaksi",
        "Sebaran nominal per struk belanja"
    )


def g_hari_bayar(d, ax):
    """Grafik perbandingan metode pembayaran (Cash vs Non-Tunai) per hari."""
    g = (
        d.groupby("hari", observed=True)[["cash_of_hand", "non_tunai"]]
        .sum()
        .reindex(HARI)
        .fillna(0)
    )

    if g.sum().sum() == 0:
        tidak_ada_data(ax)
        return

    x = np.arange(len(HARI))
    width = 0.36

    ax.bar(
        x - width / 2,
        g["cash_of_hand"],
        width=width,
        color=MINT,
        label="Cash of Hand"
    )
    ax.bar(
        x + width / 2,
        g["non_tunai"],
        width=width,
        color=PURPLE,
        label="Non-Tunai"
    )

    ax.set_xticks(x)
    ax.set_xticklabels([h[:3] for h in HARI], fontsize=9.5)
    ax.yaxis.set_major_formatter(rupiah_formatter())
    ax.set_ylabel("Pendapatan (Rp)")
    ax.spines["bottom"].set_color(BORDER)
    ax.legend(frameon=False, labelcolor=TEXT_MAIN)

    judul(
        ax,
        "Pendapatan Harian & Metode Bayar",
        "Perbandingan Cash vs Non-Tunai per hari dalam seminggu"
    )


# ============================================================
# 8. KOMPONEN UI
# ============================================================

def header_halaman(hal, filter_produk, filter_bulan):
    nama_hal = hal.split("  ")[-1]
    col_left, col_right = st.columns([3, 1.3])

    with col_left:
        st.markdown(
            f"""
            <div class="greeting-title">{nama_hal}</div>
            <div class="greeting-sub">Ringkasan performa penjualan parfum Sampono tahun 2026</div>
            """,
            unsafe_allow_html=True
        )

    with col_right:
        st.markdown(
            f"""
            <div style="text-align:right; padding-top:6px;">
                <span class="top-bar-pill">
                    📅 <b>{filter_bulan}</b> &nbsp;·&nbsp; 🏷️ <b>{filter_produk}</b>
                </span>
            </div>
            """,
            unsafe_allow_html=True
        )


def kartu_kpi(m, df_filtered):
    bulanan = (
        df_filtered.groupby("bulan_nama", observed=True)["total"]
        .sum()
        .dropna()
    )
    bulanan = bulanan[bulanan > 0]
    if len(bulanan) >= 2:
        pct = ((bulanan.iloc[-1] - bulanan.iloc[-2]) / bulanan.iloc[-2]) * 100
        badge_html = f'<span class="badge-up">{"↑" if pct >= 0 else "↓"} {abs(pct):.0f}%</span> vs bulan lalu'
    else:
        badge_html = '<span class="badge-neutral">Aktif</span> periode terpilih'

    cols = st.columns(4)
    cards = [
        ("Total Pendapatan", rp(m["Total Pendapatan"]), badge_html),
        ("Unit Terjual", f"{rb(m['Total Unit Terjual'])} unit", '<span class="badge-up">↑ Terjual</span> total kuantitas'),
        ("Jumlah Transaksi", f"{rb(m['Jumlah Transaksi'])}", '<span class="badge-neutral">Unik</span> ID transaksi'),
        ("Rata-rata / Transaksi", rp(m["Rata-rata Nilai Transaksi"]), '<span class="badge-neutral">AOV</span> nilai per struk'),
    ]

    for col, (title, val, footer) in zip(cols, cards):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-header">
                        <span>{title}</span>
                        <span class="kpi-info-icon">?</span>
                    </div>
                    <div class="kpi-value">{val}</div>
                    <div class="kpi-footer">{footer}</div>
                </div>
                """,
                unsafe_allow_html=True
            )


# ============================================================
# 9. SIDEBAR DAN SUMBER DATA
# ============================================================

st.sidebar.markdown(
    """
    <div style="padding: 6px 4px 16px 4px; display:flex; align-items:center; gap:10px;">
        <div style="width:32px; height:32px; border-radius:9px; background:linear-gradient(135deg, #34D399, #059669); display:flex; align-items:center; justify-content:center; color:white; font-weight:800; font-size:17px;">
            S
        </div>
        <div>
            <div style="font-size:18px; font-weight:700; color:#0F172A; line-height:1.1;">Sampono</div>
            <div style="font-size:11px; color:#64748B;">Sales Analytics</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

with st.sidebar.expander("📁 Unggah Data CSV", expanded=False):
    up_cik = st.file_uploader("CSV Cikarang (Transaksi)", type=["csv"], key="up_cik")
    up_cmh = st.file_uploader("CSV Cimahi (Total Harian)", type=["csv"], key="up_cmh")

# Load Data Cikarang
b_cik = baca_sumber(up_cik, DEF_CIK)

if b_cik is None:
    st.error(
        f"File {DEF_CIK[0]} tidak ditemukan. "
        "Simpan file di folder yang sama dengan app.py atau unggah melalui sidebar."
    )
    st.stop()

try:
    df = bersihkan_cikarang(b_cik)
except Exception as e:
    st.error(f"Data Cikarang tidak valid: {e}")
    st.stop()

if df.empty or df["tanggal"].isna().all() or df["id_transaksi"].notna().sum() == 0:
    st.error("Data Cikarang kosong atau format tanggal/ID tidak valid.")
    st.stop()

# Load Data Cimahi
b_cmh = baca_sumber(up_cmh, DEF_CMH)
cmh = None
if b_cmh is not None:
    try:
        cmh = bersihkan_cimahi(b_cmh)
    except Exception:
        cmh = None


# ============================================================
# 10. NAVIGASI DAN FILTER GLOBAL (RADIO SIDEBAR)
# ============================================================

if "halaman" not in st.session_state:
    st.session_state["halaman"] = HAL[0]

st.sidebar.radio(
    "Pilih halaman",
    HAL,
    key="halaman",
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    "<div style='font-size:12px; font-weight:600; color:#64748B; margin-bottom:8px;'>FILTER DATA</div>",
    unsafe_allow_html=True
)

produk_tersedia = sorted(df["produk"].dropna().astype(str).unique())
bulan_tersedia = list(df["bulan_nama"].cat.categories)

st.sidebar.selectbox("Varian Produk", ["Semua"] + produk_tersedia, key="f_produk")
st.sidebar.selectbox("Bulan", ["Semua"] + bulan_tersedia, key="f_bulan")


def reset_filter():
    st.session_state["f_produk"] = "Semua"
    st.session_state["f_bulan"] = "Semua"


st.sidebar.button(
    "↺ Reset Filter",
    key="btn_reset_filter",
    use_container_width=True,
    on_click=reset_filter
)

tanggal_akhir = df["tanggal"].max()
st.sidebar.markdown("---")
st.sidebar.caption(f"Update terakhir: {tanggal_akhir:%d %b %Y}")


# ============================================================
# 11. FILTER DATA
# ============================================================

d = df.copy()

if st.session_state["f_produk"] != "Semua":
    d = d[d["produk"] == st.session_state["f_produk"]]

if st.session_state["f_bulan"] != "Semua":
    d = d[d["bulan_nama"] == st.session_state["f_bulan"]]

hal = st.session_state["halaman"]
header_halaman(hal, st.session_state["f_produk"], st.session_state["f_bulan"])
m = ukuran(d)

if hal != HAL[3] and d.empty:
    st.warning("Tidak ada data untuk kombinasi filter ini. Silakan tekan Reset Filter.")
    st.stop()


# ============================================================
# 12. HALAMAN 1 - OVERVIEW
# ============================================================

if hal == HAL[0]:

    kartu_kpi(m, d)

    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

    col_main, col_side = st.columns([1.55, 1], gap="medium")

    with col_main:
        with st.container(border=True):
            fig, ax = plt.subplots(figsize=(8.2, 4.3))
            g_tren_bar(d, ax, bulan_tersedia)
            tampil(fig)

    with col_side:
        with st.container(border=True):
            fig, ax = plt.subplots(figsize=(5.8, 4.3))
            g_donut_produk(d, ax)
            tampil(fig)


# ============================================================
# 13. HALAMAN 2 - PRODUK
# ============================================================

elif hal == HAL[1]:

    metrik = st.radio(
        "Ukuran analisis",
        ["Pendapatan", "Unit"],
        horizontal=True,
        key="metrik_bar"
    )

    kolom = "total" if metrik == "Pendapatan" else "qty"

    with st.container(border=True):
        fig, ax = plt.subplots(figsize=(11, 5.2))
        s = g_batang(d, ax, kolom)
        tampil(fig)

    if not s.empty:
        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Produk Terlaris", str(s.index[0]))
        with col2:
            st.metric(
                f"Total {metrik} Tertinggi",
                rp(s.iloc[0]) if metrik == "Pendapatan" else f"{rb(s.iloc[0])} unit"
            )


# ============================================================
# 14. HALAMAN 3 - WAKTU DAN DISTRIBUSI
# ============================================================

elif hal == HAL[2]:

    c1, c2 = st.columns(2, gap="medium")

    with c1:
        with st.container(border=True):
            fig, ax = plt.subplots(figsize=(7, 4.8))
            g_hist(d, ax)
            tampil(fig)

    with c2:
        with st.container(border=True):
            fig, ax = plt.subplots(figsize=(7, 4.8))
            g_hari_bayar(d, ax)
            tampil(fig)


# ============================================================
# 15. HALAMAN 4 - CIKARANG VS CIMAHI
# ============================================================

elif hal == HAL[3]:

    harian_cik = (
        df.dropna(subset=["tanggal"])
        .groupby("tanggal", as_index=False)["total"]
        .sum()
        .rename(columns={"total": "total_harian"})
    )

    harian_cik["bulan_nama"] = (
        harian_cik["tanggal"]
        .dt.month
        .map(MAP_BULAN_ID)
    )

    if cmh is None:
        st.info("File Cimahi belum tersedia. Unggah cimahi_harian.csv melalui sidebar.")
    else:
        cm = cmh.dropna(subset=["tanggal", "total_harian"]).copy()

        if len(cm) == 0:
            st.info("Belum ada nilai total_harian Cimahi yang valid.")
        else:
            gab = pd.concat(
                [
                    harian_cik.assign(lokasi="Cikarang"),
                    cm[["tanggal", "total_harian", "bulan_nama"]].assign(lokasi="Cimahi")
                ],
                ignore_index=True
            )

            # Cari bulan yang beririsan antara Cikarang dan Cimahi
            bulan_irisan = sorted(
                set(harian_cik["bulan_nama"].dropna()).intersection(
                    set(cm["bulan_nama"].dropna())
                ),
                key=lambda x: URUT_BULAN.index(x) if x in URUT_BULAN else 99
            )

            irisan = gab[gab["bulan_nama"].isin(bulan_irisan)].copy() if bulan_irisan else gab.copy()
            rata = irisan.groupby("lokasi")["total_harian"].mean()
            label_irisan = f"{bulan_irisan[0]}–{bulan_irisan[-1]}" if len(bulan_irisan) > 1 else (bulan_irisan[0] if bulan_irisan else "2026")

            k1, k2 = st.columns(2)
            with k1:
                st.metric(f"Rata-rata Harian Cikarang ({label_irisan})", rp(rata.get("Cikarang", np.nan)))
            with k2:
                st.metric(f"Rata-rata Harian Cimahi ({label_irisan})", rp(rata.get("Cimahi", np.nan)))

            st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

            col1, col2 = st.columns([1, 1.5], gap="medium")

            KOORD = {
                "Cikarang": (-6.26, 107.15),
                "Cimahi": (-6.88, 107.54)
            }

            with col1:
                with st.container(border=True):
                    fig, ax = plt.subplots(figsize=(5.5, 4.8))

                    for lokasi, (lat, lon) in KOORD.items():
                        if lokasi in rata.index:
                            ukuran_bubble = max(rata[lokasi] / 4000, 80)
                            ax.scatter(
                                lon,
                                lat,
                                s=ukuran_bubble,
                                color=PURPLE if lokasi == "Cimahi" else MINT,
                                alpha=0.85,
                                edgecolor=TEXT_MAIN,
                                linewidth=1.2
                            )
                            ax.annotate(
                                f"{lokasi}\n{rp(rata[lokasi])}/hari",
                                (lon, lat),
                                xytext=(12, -4),
                                textcoords="offset points",
                                fontsize=9,
                                color=TEXT_MAIN,
                                fontweight="bold"
                            )

                    ax.set_xlim(106.9, 107.8)
                    ax.set_ylim(-7.1, -6.0)
                    ax.set_xlabel("Longitude")
                    ax.set_ylabel("Latitude")
                    ax.grid(True, axis="both", color=GRID)

                    judul(ax, "Sebaran Lokasi & Rata-rata", f"Periode {label_irisan} 2026")
                    tampil(fig)

            with col2:
                with st.container(border=True):
                    fig, ax = plt.subplots(figsize=(8, 4.8))

                    bulanan = (
                        gab.groupby(["bulan_nama", "lokasi"], as_index=False)["total_harian"]
                        .sum()
                    )

                    bulan_tampil = [
                        b for b in URUT_BULAN
                        if b in bulanan["bulan_nama"].unique()
                    ]

                    piv = (
                        bulanan.pivot(index="bulan_nama", columns="lokasi", values="total_harian")
                        .reindex(bulan_tampil)
                    )

                    x = np.arange(len(piv.index))
                    width = 0.36

                    if "Cikarang" in piv.columns:
                        ax.bar(
                            x - width / 2,
                            piv["Cikarang"].fillna(0),
                            width=width,
                            color=MINT,
                            label="Cikarang"
                        )

                    if "Cimahi" in piv.columns:
                        ax.bar(
                            x + width / 2,
                            piv["Cimahi"].fillna(0),
                            width=width,
                            color=PURPLE,
                            label="Cimahi"
                        )

                    ax.set_xticks(x)
                    ax.set_xticklabels(piv.index)
                    ax.yaxis.set_major_formatter(rupiah_formatter())
                    ax.set_ylabel("Pendapatan Bulanan (Rp)")
                    ax.spines["bottom"].set_color(BORDER)
                    ax.legend(frameon=False, labelcolor=TEXT_MAIN)

                    judul(ax, "Perbandingan Pendapatan Bulanan", "Cikarang vs Cimahi (2026)")
                    tampil(fig)