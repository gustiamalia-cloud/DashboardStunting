"""Tema visual marun-rose elegan dengan wallpaper anak, layar loading onboarding, kartu KPI, dan komponen antarmuka PantauBalita."""

from __future__ import annotations

import base64
import os
import time
from typing import Optional

import streamlit as st

HERO_IMAGE_PATH = os.path.join("assets", "anak_hero.png")
BANNER_IMAGE_PATH = os.path.join("assets", "anak_banner.png")
WALLPAPER_IMAGE_PATH = os.path.join("assets", "anak_wallpaper.jpg")
LOGO_ICON_PATH = os.path.join("assets", "icon_logo.png")
KPI_ICON_PATHS = {
    "stunting": os.path.join("assets", "icon_stunting.png"),
    "underweight": os.path.join("assets", "icon_underweight.png"),
    "wasting": os.path.join("assets", "icon_wasting.png"),
    "overweight": os.path.join("assets", "icon_overweight.png"),
}


@st.cache_data(show_spinner=False)
def _load_image_b64(path: str) -> str:
    """Membaca dan meng-cache file gambar sebagai string base64."""
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def _build_sidebar_brand_html() -> str:
    """Membangun kartu merek sidebar dengan ikon PNG yang aman dari sanitasi SVG."""
    logo_b64 = _load_image_b64(LOGO_ICON_PATH)
    logo_img = (
        f'<img src="data:image/png;base64,{logo_b64}" style="width:26px;height:26px;display:block;" alt="Logo PantauBalita" />'
        if logo_b64
        else '<span style="font-size:20px;line-height:1;">📊</span>'
    )
    return f"""
<div style="
    background: linear-gradient(155deg, rgba(255,255,255,0.96) 55%, rgba(252,236,239,0.96) 100%);
    border: 1.5px solid #F0D2DA;
    border-radius: 18px;
    padding: 15px 15px 13px 15px;
    box-shadow: 0 6px 18px rgba(142, 27, 58, 0.08);
    margin-bottom: 14px;
">
  <div style="display:flex;align-items:center;gap:12px;margin-bottom:9px;">
    <div style="
        width:44px;height:44px;border-radius:13px;
        background:linear-gradient(135deg,#8E1B3A 0%,#C4496B 100%);
        display:flex;align-items:center;justify-content:center;flex-shrink:0;
        box-shadow:0 4px 12px rgba(142,27,58,0.28);
    ">
      {logo_img}
    </div>
    <div>
      <div style="font-size:18px;font-weight:800;color:#7B1B36;line-height:1.15;letter-spacing:-0.2px;">PantauBalita</div>
      <div style="font-size:11.5px;font-weight:700;color:#B83A5E;">Analisis Gizi &amp; Stunting</div>
    </div>
  </div>
  <div style="font-size:12px;color:#4B5563;line-height:1.45;">
    Visualisasi Data Prevalensi Status Gizi Balita Indonesia (2013–2025)
  </div>
</div>
"""


# Kartu merek sidebar bergaya modern dengan aksen marun-rose
SIDEBAR_BRAND_HTML = _build_sidebar_brand_html()

# Ilustrasi vektor transparan dua anak ceria (fallback bila berkas gambar tidak tersedia)
HERO_EDITORIAL_SVG = """
<svg width="215" height="118" viewBox="0 0 215 118" fill="none" xmlns="http://www.w3.org/2000/svg" style="flex-shrink:0;">
  <path d="M18 34L22 30M15 44L20 43" stroke="#FDE68A" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M196 32L200 28M198 43L203 42" stroke="#FDE68A" stroke-width="2.2" stroke-linecap="round"/>
  <circle cx="108" cy="20" r="3" fill="#FDE68A" opacity="0.85"/>
  <path d="M34 69 L24 51" stroke="#FDBA74" stroke-width="7.5" stroke-linecap="round"/>
  <path d="M84 69 L94 51" stroke="#FDBA74" stroke-width="7.5" stroke-linecap="round"/>
  <circle cx="24" cy="50" r="4.2" fill="#FDBA74"/>
  <circle cx="94" cy="50" r="4.2" fill="#FDBA74"/>
  <path d="M39 71 C39 63 79 63 79 71 L82 118 L36 118 Z" fill="#9F1239"/>
  <rect x="44" y="96" width="30" height="22" rx="4" fill="#FFF1F2" opacity="0.25"/>
  <circle cx="59" cy="46" r="22" fill="#FDBA74"/>
  <path d="M37 42 C38 22 80 22 81 42 C74 32 44 32 37 42 Z" fill="#432825"/>
  <path d="M44 27 C49 21 67 21 73 27" stroke="#5A3834" stroke-width="3" stroke-linecap="round"/>
  <circle cx="51" cy="46" r="2.3" fill="#1F2937"/>
  <circle cx="67" cy="46" r="2.3" fill="#1F2937"/>
  <circle cx="46" cy="51" r="3" fill="#FB7185" opacity="0.45"/>
  <circle cx="72" cy="51" r="3" fill="#FB7185" opacity="0.45"/>
  <path d="M52 54 Q59 61 66 54" stroke="#7C2D12" stroke-width="2.2" stroke-linecap="round" fill="none"/>
  <path d="M126 73 L116 56" stroke="#FED7AA" stroke-width="7" stroke-linecap="round"/>
  <path d="M174 73 L184 56" stroke="#FED7AA" stroke-width="7" stroke-linecap="round"/>
  <circle cx="116" cy="55" r="4" fill="#FED7AA"/>
  <circle cx="184" cy="55" r="4" fill="#FED7AA"/>
  <path d="M131 74 C131 66 169 66 169 74 L173 118 L127 118 Z" fill="#FB7185"/>
  <circle cx="127" cy="40" r="8" fill="#432825"/>
  <circle cx="173" cy="40" r="8" fill="#432825"/>
  <circle cx="129" cy="43" r="2.5" fill="#F43F5E"/>
  <circle cx="171" cy="43" r="2.5" fill="#F43F5E"/>
  <circle cx="150" cy="49" r="20.5" fill="#FED7AA"/>
  <path d="M129.5 45 C131 27 169 27 170.5 45 C163 36 137 36 129.5 45 Z" fill="#432825"/>
  <circle cx="143" cy="49" r="2.2" fill="#1F2937"/>
  <circle cx="157" cy="49" r="2.2" fill="#1F2937"/>
  <circle cx="138" cy="54" r="2.8" fill="#FB7185" opacity="0.45"/>
  <circle cx="162" cy="54" r="2.8" fill="#FB7185" opacity="0.45"/>
  <path d="M144 56 Q150 62 156 56" stroke="#7C2D12" stroke-width="2.1" stroke-linecap="round" fill="none"/>
</svg>
"""

# Ikon lingkaran pastel untuk 4 kartu KPI
KPI_ICONS = {
    "stunting": """
    <div style="width:54px;height:54px;border-radius:16px;background:linear-gradient(135deg,#FCE7EC,#FAD2DD);border:1px solid #F5B8C8;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px rgba(159,58,75,0.12);">
      <svg width="28" height="28" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="14" cy="14" r="9" fill="#FDBA74"/>
        <path d="M5.5 13C6.5 6.5 21.5 6.5 22.5 13C19 9.5 9 9.5 5.5 13Z" fill="#4A2C2A"/>
        <circle cx="11" cy="14.5" r="1.2" fill="#1F2937"/>
        <circle cx="17" cy="14.5" r="1.2" fill="#1F2937"/>
        <path d="M11.5 18Q14 20 16.5 18" stroke="#9A3412" stroke-width="1.5" stroke-linecap="round" fill="none"/>
      </svg>
    </div>""",
    "underweight": """
    <div style="width:54px;height:54px;border-radius:16px;background:linear-gradient(135deg,#E6FAF5,#CCFBF1);border:1px solid #99F6E4;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px rgba(13,148,136,0.12);">
      <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect x="3.5" y="3.5" width="17" height="17" rx="4.5" fill="#0D9488"/>
        <path d="M7.5 12A4.5 4.5 0 0 1 16.5 12Z" fill="#FFFFFF"/>
        <path d="M12 12L14.5 9" stroke="#0D9488" stroke-width="1.8" stroke-linecap="round"/>
      </svg>
    </div>""",
    "wasting": """
    <div style="width:54px;height:54px;border-radius:16px;background:linear-gradient(135deg,#FEF3C7,#FDE68A);border:1px solid #FCD34D;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px rgba(217,119,6,0.12);">
      <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <circle cx="11" cy="11" r="6" fill="#FBBF24" stroke="#D97706" stroke-width="1.5"/>
        <circle cx="11" cy="11" r="2.2" fill="#FFFBEB"/>
        <path d="M11 17H19.5" stroke="#D97706" stroke-width="2.5" stroke-linecap="round"/>
      </svg>
    </div>""",
    "overweight": """
    <div style="width:54px;height:54px;border-radius:16px;background:linear-gradient(135deg,#EDE9FE,#DDD6FE);border:1px solid #C4B5FD;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 10px rgba(139,92,246,0.12);">
      <svg width="26" height="26" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect x="3.5" y="3.5" width="17" height="17" rx="4.5" fill="#8B5CF6"/>
        <path d="M7.5 12A4.5 4.5 0 0 1 16.5 12Z" fill="#FFFFFF"/>
        <path d="M12 12L15 9.5" stroke="#8B5CF6" stroke-width="1.8" stroke-linecap="round"/>
      </svg>
    </div>""",
}

KPI_CARD_THEMES = {
    "stunting": ("linear-gradient(155deg, rgba(255,255,255,0.95) 40%, rgba(255,240,244,0.95) 100%)", "#F3BAC7"),
    "underweight": ("linear-gradient(155deg, rgba(255,255,255,0.95) 40%, rgba(235,252,247,0.95) 100%)", "#9CE8D6"),
    "wasting": ("linear-gradient(155deg, rgba(255,255,255,0.95) 40%, rgba(255,248,232,0.95) 100%)", "#F9D68A"),
    "overweight": ("linear-gradient(155deg, rgba(255,255,255,0.95) 40%, rgba(245,242,255,0.95) 100%)", "#D1C1FA"),
}


def _wallpaper_css_block() -> str:
    """Menghasilkan aturan CSS wallpaper anak-anak yang lembut dan menjaga keterbacaan kartu."""
    wp_b64 = _load_image_b64(WALLPAPER_IMAGE_PATH)
    if not wp_b64:
        return """
            .stApp {
                background:
                    radial-gradient(circle at 85% 12%, rgba(222, 122, 146, 0.16) 0%, transparent 42%),
                    radial-gradient(circle at 18% 82%, rgba(184, 58, 94, 0.10) 0%, transparent 45%),
                    #FFF9FA;
            }
        """
    return f"""
            .stApp {{
                background-color: #FFF8F9;
                background-image:
                    linear-gradient(180deg, rgba(255, 250, 251, 0.22) 0%, rgba(255, 246, 248, 0.30) 100%),
                    url("data:image/jpeg;base64,{wp_b64}");
                background-size: cover;
                background-position: center bottom;
                background-repeat: no-repeat;
                background-attachment: fixed;
            }}
            section[data-testid="stMain"] {{
                background-color: transparent !important;
                background-image:
                    linear-gradient(180deg, rgba(255, 250, 251, 0.14) 0%, rgba(255, 247, 249, 0.24) 100%),
                    url("data:image/jpeg;base64,{wp_b64}") !important;
                background-size: cover !important;
                background-position: center bottom !important;
                background-repeat: no-repeat !important;
                background-attachment: scroll !important;
            }}
    """


def inject_global_styles() -> None:
    """Menyuntikkan CSS global bernuansa marun-rose dengan wallpaper anak dan kartu glassmorphism."""
    wallpaper_css = _wallpaper_css_block()
    st.markdown(
        f"""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

            html, body, .stApp, [class*="css"] {{
                font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
            }}

            {wallpaper_css}

            .block-container {{
                padding-top: 2.5rem !important;
                padding-bottom: 5.5rem !important;
                max-width: 1380px !important;
            }}
            header[data-testid="stHeader"] {{
                background: rgba(255, 248, 250, 0.35) !important;
                backdrop-filter: blur(8px);
                -webkit-backdrop-filter: blur(8px);
            }}

            /* Judul halaman & subjudul dengan aksen rapi */
            .block-container h1, .block-container h2 {{
                color: #6B162E !important;
                font-weight: 800 !important;
                letter-spacing: -0.3px !important;
                margin-bottom: 0.55rem !important;
                display: inline-block;
                background: rgba(255, 255, 255, 0.78);
                backdrop-filter: blur(6px);
                padding: 6px 14px;
                border-radius: 12px;
                border-left: 4px solid #9F3A4B;
                box-shadow: 0 2px 10px rgba(142, 27, 58, 0.05);
            }}
            .block-container h3 {{
                color: #7B1B36 !important;
                font-weight: 700 !important;
                letter-spacing: -0.2px !important;
            }}
            .block-container hr {{
                margin: 1.35rem 0 !important;
                border: none !important;
                height: 1.5px !important;
                background: linear-gradient(90deg, transparent 0%, #ECC8D1 25%, #E3AEB9 50%, #ECC8D1 75%, transparent 100%) !important;
            }}

            /* Sidebar marun-rose frosted glass */
            section[data-testid="stSidebar"] {{
                background: linear-gradient(180deg, rgba(255, 244, 247, 0.92) 0%, rgba(255, 255, 255, 0.90) 100%) !important;
                backdrop-filter: blur(12px);
                -webkit-backdrop-filter: blur(12px);
                border-right: 1.5px solid #F0D2DA;
                box-shadow: 4px 0 20px rgba(142, 27, 58, 0.05);
            }}
            section[data-testid="stSidebar"] > div:first-child {{
                padding-top: 1rem;
            }}
            section[data-testid="stSidebar"] hr {{
                margin: 0.75rem 0 !important;
                border-color: #F0D6DC !important;
            }}

            /* Tombol preset sidebar bentuk kapsul */
            section[data-testid="stSidebar"] button {{
                border-radius: 999px !important;
                padding: 6px 10px !important;
                min-height: 36px !important;
                font-size: 12.5px !important;
                font-weight: 600 !important;
                transition: all 0.18s ease !important;
            }}
            section[data-testid="stSidebar"] button[kind="primary"] {{
                background: linear-gradient(135deg, #8E1B3A 0%, #B83A5E 100%) !important;
                color: #FFFFFF !important;
                border: 1px solid #8E1B3A !important;
                box-shadow: 0 3px 10px rgba(142, 27, 58, 0.24) !important;
            }}
            section[data-testid="stSidebar"] button[kind="secondary"] {{
                background: rgba(255, 255, 255, 0.95) !important;
                color: #7B1B36 !important;
                border: 1px solid #E8C5CE !important;
            }}
            section[data-testid="stSidebar"] button[kind="secondary"]:hover {{
                background: #FCECEF !important;
                border-color: #B83A5E !important;
                transform: translateY(-1px);
            }}
            section[data-testid="stSidebar"] button p {{
                font-size: 12.5px !important;
                font-weight: 600 !important;
                white-space: nowrap !important;
            }}

            /* Dropdown Filter Sidebar */
            section[data-testid="stSidebar"] div[data-baseweb="select"] > div {{
                background-color: rgba(255, 255, 255, 0.96);
                border-radius: 12px;
                border: 1.5px solid #E8C5CE;
                min-height: 40px;
                box-shadow: 0 2px 6px rgba(142, 27, 58, 0.05);
            }}
            section[data-testid="stSidebar"] div[data-baseweb="select"] > div:focus-within {{
                border-color: #9F3A4B;
                box-shadow: 0 0 0 2.5px rgba(159, 58, 75, 0.16);
            }}
            section[data-testid="stSidebar"] span[data-baseweb="tag"] {{
                background-color: #9F3A4B !important;
                color: #FFFFFF !important;
                border-radius: 999px !important;
                font-size: 12px !important;
                font-weight: 600 !important;
            }}
            .pb-filter-summary {{
                background: linear-gradient(155deg, rgba(255,255,255,0.96) 55%, rgba(253,242,244,0.96) 100%);
                border: 1px solid #F0D6DC;
                border-radius: 14px;
                padding: 11px 13px;
                font-size: 12.5px;
                color: #374151;
                margin-top: 8px;
                line-height: 1.5;
                display: flex;
                align-items: flex-start;
                gap: 10px;
                box-shadow: 0 3px 10px rgba(142, 27, 58, 0.06);
            }}

            /* Navigasi Halaman Kapsul Mengambang di Atas (Glass Dock) */
            .st-key-top_nav {{
                background: rgba(255, 255, 255, 0.88);
                backdrop-filter: blur(12px);
                -webkit-backdrop-filter: blur(12px);
                border: 1.5px solid #F1D3DC;
                border-radius: 20px;
                padding: 7px 8px;
                margin-bottom: 16px;
                box-shadow: 0 6px 22px rgba(142, 27, 58, 0.08);
            }}
            .st-key-top_nav button {{
                border-radius: 14px !important;
                padding: 8px 12px !important;
                min-height: 40px !important;
                white-space: nowrap !important;
                transition: all 0.18s ease !important;
            }}
            .st-key-top_nav button[kind="secondary"] {{
                background: rgba(255, 255, 255, 0.72) !important;
                color: #374151 !important;
                border: 1px solid transparent !important;
                box-shadow: none !important;
            }}
            .st-key-top_nav button[kind="secondary"]:hover {{
                background: #FCECEF !important;
                color: #8E1B3A !important;
                border-color: #E7BAC6 !important;
                transform: translateY(-1px);
            }}
            .st-key-top_nav button[kind="primary"] {{
                background: linear-gradient(135deg, #8E1B3A 0%, #B83A5E 100%) !important;
                color: #FFFFFF !important;
                border: 1px solid #8E1B3A !important;
                box-shadow: 0 4px 14px rgba(142, 27, 58, 0.28) !important;
            }}
            .st-key-top_nav button p {{
                font-size: 13.5px !important;
                font-weight: 600 !important;
                margin: 0 !important;
            }}

            /* Tombol konten (Jelaskan grafik ini, Toggle Pie/Donut, dll) */
            section[data-testid="stMain"] .stButton > button[kind="secondary"] {{
                background: rgba(255, 255, 255, 0.92) !important;
                backdrop-filter: blur(8px);
                color: #8E1B3A !important;
                border: 1.5px solid #EBC4CE !important;
                border-radius: 999px !important;
                padding: 5px 16px !important;
                font-size: 13px !important;
                font-weight: 600 !important;
                box-shadow: 0 2px 8px rgba(142, 27, 58, 0.06) !important;
                transition: all 0.16s ease !important;
            }}
            section[data-testid="stMain"] .stButton > button[kind="secondary"]:hover {{
                background: #FCECEF !important;
                border-color: #B83A5E !important;
                transform: translateY(-1px);
                box-shadow: 0 4px 12px rgba(142, 27, 58, 0.12) !important;
            }}

            /* Hero Banner Gradien Rose-Marun */
            .pb-hero {{
                position: relative;
                background: linear-gradient(115deg, #7C1531 0%, #AC3254 50%, #D96E89 100%);
                border: 1px solid rgba(255, 255, 255, 0.25);
                border-radius: 22px;
                padding: 18px 24px;
                color: #FFFFFF;
                margin-top: 2px;
                margin-bottom: 14px;
                box-shadow: 0 12px 30px rgba(142, 27, 58, 0.22);
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 20px;
                overflow: hidden;
            }}
            .pb-hero::before {{
                content: "";
                position: absolute;
                top: -45px;
                right: 22%;
                width: 190px;
                height: 190px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(255,255,255,0.14) 0%, transparent 70%);
                pointer-events: none;
            }}
            .pb-hero-title {{
                font-size: 22px;
                font-weight: 800;
                margin: 0 0 3px 0;
                line-height: 1.2;
                letter-spacing: -0.3px;
            }}
            .pb-badge {{
                display: inline-flex;
                align-items: center;
                gap: 5px;
                background: rgba(255, 255, 255, 0.18);
                backdrop-filter: blur(6px);
                border: 1px solid rgba(255, 255, 255, 0.36);
                color: #FFFFFF;
                padding: 4px 12px;
                border-radius: 999px;
                font-size: 12px;
                font-weight: 600;
            }}

            /* Kartu KPI Kustom Halaman 1 */
            .pb-kpi-card {{
                border-radius: 18px;
                padding: 16px 18px;
                backdrop-filter: blur(10px);
                -webkit-backdrop-filter: blur(10px);
                box-shadow: 0 6px 20px rgba(142, 27, 58, 0.06);
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 10px;
                min-height: 124px;
                transition: transform 0.2s ease, box-shadow 0.2s ease;
            }}
            .pb-kpi-card:hover {{
                transform: translateY(-2px);
                box-shadow: 0 10px 26px rgba(142, 27, 58, 0.11);
            }}
            .pb-kpi-label {{
                font-size: 13px;
                font-weight: 700;
                color: #4B5563;
                margin-bottom: 4px;
            }}
            .pb-kpi-val {{
                font-size: 30px;
                font-weight: 800;
                color: #111827;
                line-height: 1.1;
                letter-spacing: -0.5px;
                margin-bottom: 8px;
            }}
            .pb-kpi-delta-bad {{
                display: inline-block;
                background: #FCE7EC;
                color: #9F1239;
                font-size: 11.5px;
                font-weight: 700;
                padding: 3px 10px;
                border-radius: 999px;
            }}
            .pb-kpi-delta-good {{
                display: inline-block;
                background: #DCFCE7;
                color: #15803D;
                font-size: 11.5px;
                font-weight: 700;
                padding: 3px 10px;
                border-radius: 999px;
            }}
            .pb-kpi-delta-neutral {{
                display: inline-block;
                background: #F1F5F9;
                color: #475569;
                font-size: 11.5px;
                font-weight: 700;
                padding: 3px 10px;
                border-radius: 999px;
            }}

            /* Kartu Grafik, Metrik, Tabel & Kontrol (Frosted Glass) */
            div[data-testid="stMetric"] {{
                background: rgba(255, 255, 255, 0.92);
                backdrop-filter: blur(10px);
                border: 1.5px solid #F0D6DC;
                border-top: 4px solid #9F3A4B;
                padding: 13px 16px;
                border-radius: 16px;
                box-shadow: 0 5px 16px rgba(142, 27, 58, 0.06);
            }}
            div[data-testid="stPlotlyChart"] {{
                background: rgba(255, 255, 255, 0.92);
                backdrop-filter: blur(10px);
                -webkit-backdrop-filter: blur(10px);
                border: 1.5px solid #F0D6DC;
                border-radius: 18px;
                padding: 12px 14px 6px 14px;
                box-shadow: 0 6px 20px rgba(142, 27, 58, 0.06);
            }}
            div[data-testid="stDataFrame"], div[data-testid="stPyplot"] {{
                background: rgba(255, 255, 255, 0.94);
                backdrop-filter: blur(8px);
                border: 1.5px solid #F0D6DC;
                border-radius: 16px;
                padding: 8px;
                box-shadow: 0 4px 14px rgba(142, 27, 58, 0.05);
            }}
            div[data-testid="stAlert"] {{
                background: rgba(255, 255, 255, 0.92) !important;
                backdrop-filter: blur(8px);
                border-radius: 14px !important;
                border: 1px solid #F0D6DC !important;
                box-shadow: 0 3px 12px rgba(142, 27, 58, 0.05);
            }}
            div[data-testid="stVerticalBlockBorderWrapper"] {{
                background: rgba(255, 255, 255, 0.92) !important;
                backdrop-filter: blur(8px);
                border-radius: 16px !important;
                border-color: #F0D6DC !important;
                box-shadow: 0 4px 16px rgba(142, 27, 58, 0.05);
            }}

            /* Input & Selectbox di area utama */
            section[data-testid="stMain"] div[data-baseweb="select"] > div,
            section[data-testid="stMain"] div[data-baseweb="input"] > div {{
                background-color: rgba(255, 255, 255, 0.94) !important;
                border-radius: 12px !important;
                border: 1.5px solid #ECC8D1 !important;
            }}
            section[data-testid="stMain"] div[role="radiogroup"] {{
                background: rgba(255, 255, 255, 0.85);
                backdrop-filter: blur(8px);
                border: 1px solid #F0D6DC;
                border-radius: 12px;
                padding: 6px 12px;
            }}

            /* Tabs */
            .stTabs [data-baseweb="tab-list"] {{
                gap: 8px;
                background: rgba(255, 255, 255, 0.78);
                backdrop-filter: blur(8px);
                padding: 6px;
                border-radius: 14px;
                border: 1px solid #F0D6DC;
            }}
            .stTabs [data-baseweb="tab"] {{
                background-color: transparent;
                border-radius: 10px;
                padding: 8px 16px;
                font-weight: 600;
                color: #4B5563;
            }}
            .stTabs [aria-selected="true"] {{
                background: linear-gradient(135deg, #8E1B3A 0%, #B83A5E 100%) !important;
                color: #FFFFFF !important;
                box-shadow: 0 3px 10px rgba(142, 27, 58, 0.22);
            }}

            /* Kotak cerita & penjelasan grafik */
            .pb-chart-why {{
                background: rgba(255, 255, 255, 0.86);
                backdrop-filter: blur(6px);
                border: 1px solid #F1D6DD;
                border-radius: 12px;
                padding: 8px 12px;
                margin-top: 6px;
                margin-bottom: 8px;
                font-size: 12.5px;
                color: #4B5563;
                line-height: 1.45;
            }}

            /* Tombol pil melayang AI Sobat Pantau di sudut kanan bawah */
            .st-key-sobat_fab {{
                position: fixed !important;
                bottom: 22px !important;
                right: 24px !important;
                z-index: 9999 !important;
                width: auto !important;
                background: transparent !important;
            }}
            .st-key-sobat_fab button {{
                width: auto !important;
                height: 48px !important;
                border-radius: 999px !important;
                background: linear-gradient(135deg, #6E1F2E 0%, #9F3A4B 100%) !important;
                color: #FFFFFF !important;
                border: 2.5px solid #FFFFFF !important;
                box-shadow: 0 8px 24px rgba(142, 27, 58, 0.36) !important;
                padding: 0 18px !important;
                display: flex !important;
                align-items: center !important;
                justify-content: center !important;
                transition: transform 0.18s ease, box-shadow 0.18s ease !important;
            }}
            .st-key-sobat_fab button p {{
                font-size: 13.5px !important;
                font-weight: 700 !important;
                white-space: nowrap !important;
                margin: 0 !important;
            }}
            .st-key-sobat_fab button:hover {{
                transform: translateY(-2px) scale(1.03) !important;
                box-shadow: 0 12px 28px rgba(142, 27, 58, 0.45) !important;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero_banner(n_years: int, n_provinces: int, n_rows: int) -> None:
    """Menampilkan header hero bernuansa marun-rose dengan ilustrasi anak ceria di kanan."""
    right_visual = HERO_EDITORIAL_SVG
    img_path = BANNER_IMAGE_PATH if os.path.exists(BANNER_IMAGE_PATH) else HERO_IMAGE_PATH
    b64 = _load_image_b64(img_path)
    if b64:
        right_visual = (
            f'<div style="background:rgba(255,255,255,0.92);padding:4px;border-radius:16px;'
            'box-shadow:0 6px 18px rgba(88,16,37,0.26);flex-shrink:0;line-height:0;">'
            f'<img src="data:image/png;base64,{b64}" '
            'style="max-height:112px;border-radius:12px;display:block;" alt="Ilustrasi PantauBalita" />'
            '</div>'
        )

    logo_b64 = _load_image_b64(LOGO_ICON_PATH)
    hero_logo_html = (
        f'<img src="data:image/png;base64,{logo_b64}" style="width:24px;height:24px;display:block;" alt="PantauBalita" />'
        if logo_b64
        else '<span style="font-size:20px;line-height:1;">📊</span>'
    )

    st.html(
        f"""
        <div class="pb-hero">
            <div style="flex:1;position:relative;z-index:1;">
                <div style="display:flex;align-items:center;gap:13px;margin-bottom:11px;">
                    <div style="width:44px;height:44px;border-radius:12px;background:rgba(255,255,255,0.20);border:1px solid rgba(255,255,255,0.34);display:flex;align-items:center;justify-content:center;flex-shrink:0;">
                        {hero_logo_html}
                    </div>
                    <div>
                        <div class="pb-hero-title">PantauBalita — Analisis Status Gizi Balita Indonesia</div>
                        <div style="font-size:13.5px;opacity:0.95;">
                            Dashboard Visualisasi Data Prevalensi Stunting &amp; Indikator Gizi (2013–2025)
                        </div>
                    </div>
                </div>
                <div style="display:flex;flex-wrap:wrap;gap:8px;">
                    <span class="pb-badge">👥 {n_rows:,} Pengamatan Aktif</span>
                    <span class="pb-badge">📍 {n_provinces} Provinsi</span>
                    <span class="pb-badge">📅 {n_years} Tahun</span>
                    <span class="pb-badge">🛡️ Standar Kategori WHO</span>
                </div>
            </div>
            <div style="position:relative;z-index:1;">{right_visual}</div>
        </div>
        """
    )


def render_kpi_card(
    title: str,
    value_str: str,
    diff: Optional[float],
    prev_year: int,
    accent_color: str,
    icon_key: str,
) -> None:
    """Merender kartu KPI modern berwarna dengan gradien lembut dan border selaras."""
    if diff is None:
        delta_html = '<span class="pb-kpi-delta-neutral">Tidak ada tahun pembanding</span>'
    else:
        diff_fmt = f"{diff:+.2f} p.p. vs {prev_year}".replace(".", ",")
        if diff > 0:
            delta_html = f'<span class="pb-kpi-delta-bad">▲ {diff_fmt}</span>'
        elif diff < 0:
            delta_html = f'<span class="pb-kpi-delta-good">▼ {diff_fmt}</span>'
        else:
            delta_html = f'<span class="pb-kpi-delta-neutral">● {diff_fmt}</span>'

    bg_grad, border_col = KPI_CARD_THEMES.get(icon_key, ("#FFFFFF", "#EAD1D6"))
    icon_b64 = _load_image_b64(KPI_ICON_PATHS.get(icon_key, ""))
    if icon_b64:
        icon_html = (
            f'<img src="data:image/png;base64,{icon_b64}" '
            f'style="width:62px;height:62px;border-radius:15px;object-fit:cover;display:block;'
            f'border:1.5px solid {border_col};box-shadow:0 4px 12px rgba(142,27,58,0.10);" '
            f'alt="{title}" />'
        )
    else:
        icon_html = KPI_ICONS.get(icon_key, "")

    st.html(
        f"""
        <div class="pb-kpi-card" style="background:{bg_grad};border:1.5px solid {border_col};">
            <div>
                <div class="pb-kpi-label">{title}</div>
                <div class="pb-kpi-val">{value_str}</div>
                {delta_html}
            </div>
            <div style="flex-shrink:0;">{icon_html}</div>
        </div>
        """
    )


def render_splash_onboarding(load_data_fn, warm_ml_fn) -> None:
    """Menampilkan layar splash/loading onboarding dengan wallpaper & ilustrasi anak sebelum masuk ke dashboard."""
    st.markdown(
        """
        <style>
            section[data-testid="stSidebar"] { display: none !important; }
            .block-container { padding-top: 2.6rem !important; max-width: 760px !important; }
            @keyframes pbFadeUp {
                from { opacity: 0; transform: translateY(12px); }
                to { opacity: 1; transform: translateY(0); }
            }
            .pb-splash-card {
                background: linear-gradient(180deg, rgba(255,255,255,0.94) 55%, rgba(255,242,245,0.95) 100%);
                backdrop-filter: blur(14px);
                -webkit-backdrop-filter: blur(14px);
                border: 1.5px solid #F0D6DC;
                border-top: 6px solid #9F3A4B;
                border-radius: 24px;
                padding: 28px 30px 24px 30px;
                box-shadow: 0 18px 42px rgba(142, 27, 58, 0.15);
                text-align: center;
                animation: pbFadeUp 0.45s ease-out;
                margin-bottom: 14px;
            }
            div[data-testid="stProgress"] > div > div > div > div {
                background: linear-gradient(90deg, #8E1B3A 0%, #D96E89 100%) !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

    img_block = ""
    img_splash = BANNER_IMAGE_PATH if os.path.exists(BANNER_IMAGE_PATH) else HERO_IMAGE_PATH
    b64 = _load_image_b64(img_splash)
    if b64:
        img_block = (
            f'<img src="data:image/png;base64,{b64}" '
            'style="width:280px;max-width:100%;border-radius:18px;border:2px solid #F0D6DC;'
            'box-shadow:0 8px 22px rgba(142,27,58,0.12);margin:0 auto 16px auto;display:block;" '
            'alt="Ilustrasi Balita Sehat" />'
        )

    st.html(
        f"""
        <div class="pb-splash-card">
            {img_block}
            <div style="font-size:12px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;color:#9F3A4B;margin-bottom:4px;">
                Dashboard Visualisasi Data
            </div>
            <div style="font-size:30px;font-weight:800;color:#7B1B36;margin-bottom:6px;letter-spacing:-0.4px;">
                PantauBalita
            </div>
            <div style="font-size:14.5px;color:#4B5563;line-height:1.55;max-width:540px;margin:0 auto 12px auto;">
                Memantau Prevalensi Stunting &amp; Status Gizi Balita Indonesia (2013–2025)
                pada 478 Kabupaten/Kota di 32 Provinsi
            </div>
            <div style="display:flex;justify-content:center;gap:8px;flex-wrap:wrap;margin-top:8px;">
                <span style="background:#FCECEF;color:#7B1B36;border:1px solid #F0D6DC;padding:5px 12px;border-radius:999px;font-size:12px;font-weight:600;">6 Halaman Interaktif</span>
                <span style="background:#FCECEF;color:#7B1B36;border:1px solid #F0D6DC;padding:5px 12px;border-radius:999px;font-size:12px;font-weight:600;">K-Means &amp; Klasifikasi</span>
                <span style="background:#FCECEF;color:#7B1B36;border:1px solid #F0D6DC;padding:5px 12px;border-radius:999px;font-size:12px;font-weight:600;">Asisten AI Sobat Pantau</span>
            </div>
        </div>
        """
    )

    progress_bar = st.progress(10, text="Menyiapkan antarmuka PantauBalita...")
    time.sleep(0.45)

    progress_bar.progress(40, text="Memuat 6.214 pengamatan data stunting & gizi balita...")
    df_all = load_data_fn()
    time.sleep(0.45)

    progress_bar.progress(75, text="Menyiapkan model K-Means, Decision Tree & Naive Bayes...")
    warm_ml_fn(df_all)
    time.sleep(0.45)

    progress_bar.progress(100, text="Dashboard siap! Membuka halaman utama...")
    time.sleep(0.35)

    st.session_state["intro_seen"] = True
    st.rerun()
