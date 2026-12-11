"""Utilitas tampilan grafik Plotly dan komponen cerita data PantauBalita."""

from __future__ import annotations

import base64
import json
import os
from typing import Callable, Optional

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.data_loader import CATEGORY_COLORS, CATEGORY_ORDER, GEOJSON_PATH, classify_stunting_pct, format_pct_val

INSIGHT_ICON_PATH = os.path.join("assets", "icon_insight.png")


@st.cache_data(show_spinner=False)
def load_indonesia_geojson(filepath: str = GEOJSON_PATH) -> Optional[dict]:
    """Memuat berkas GeoJSON batas provinsi Indonesia dan menyimpannya di cache."""
    if not os.path.exists(filepath):
        return None
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def build_thematic_map_figure(
    prov_df: pd.DataFrame,
    geojson: dict,
    metric_col: str = "stunting_pct",
    metric_label: str = "Stunting",
    scope_label: str = "",
    use_who_discrete: bool = False,
    height: int = 470,
) -> go.Figure:
    """Membangun peta tematik choropleth Indonesia (34 provinsi) dengan layer abu-abu untuk wilayah tanpa data."""
    all_gj_provs = [
        ft.get("properties", {}).get("provinsi") or ft.get("properties", {}).get("NAME_1", "")
        for ft in geojson.get("features", [])
    ]

    fig = go.Figure()

    # Layer dasar 34 provinsi agar wilayah tanpa data (NTT, Kalbar, atau luar filter) tetap terlihat
    fig.add_trace(
        go.Choropleth(
            geojson=geojson,
            locations=all_gj_provs,
            featureidkey="properties.provinsi",
            z=[0] * len(all_gj_provs),
            colorscale=[[0.0, "#E5E7EB"], [1.0, "#E5E7EB"]],
            showscale=False,
            marker_line_color="#FFFFFF",
            marker_line_width=0.9,
            hovertemplate="<b>%{location}</b><br>Data tidak tersedia pada cakupan filter<extra></extra>",
            name="Tanpa Data",
        )
    )

    if not prov_df.empty:
        plot_df = prov_df.copy()
        if "kategori" not in plot_df.columns:
            plot_df["kategori"] = plot_df["stunting_pct"].apply(classify_stunting_pct)
        plot_df["kategori_str"] = plot_df["kategori"].astype(str)

        custom_cols = ["kategori_str", "stunting_pct", "underweight_pct", "wasting_pct", "overweight_pct", "jumlah_kab"]
        for c in custom_cols:
            if c not in plot_df.columns:
                plot_df[c] = 0.0

        hover_tpl = (
            "<b>%{location}</b><br>"
            f"{metric_label}: <b>%{{z:.1f}}%</b><br>"
            "Kategori Stunting WHO: %{customdata[0]}<br>"
            "Stunting: %{customdata[1]:.1f}% · Underweight: %{customdata[2]:.1f}%<br>"
            "Wasting: %{customdata[3]:.1f}% · Overweight: %{customdata[4]:.1f}%<br>"
            "Kabupaten/Kota: %{customdata[5]:.0f}<extra></extra>"
        )

        if use_who_discrete and metric_col == "stunting_pct":
            # Render satu trace per kategori WHO agar legenda diskret sesuai warna resmi WHO
            for cat in CATEGORY_ORDER:
                sub = plot_df[plot_df["kategori_str"] == cat]
                if sub.empty:
                    continue
                fig.add_trace(
                    go.Choropleth(
                        geojson=geojson,
                        locations=sub["provinsi"],
                        featureidkey="properties.provinsi",
                        z=sub[metric_col],
                        colorscale=[[0.0, CATEGORY_COLORS[cat]], [1.0, CATEGORY_COLORS[cat]]],
                        showscale=False,
                        showlegend=True,
                        name=f"{cat} ({len(sub)})",
                        marker_line_color="#FFFFFF",
                        marker_line_width=1.0,
                        customdata=sub[custom_cols].to_numpy(),
                        hovertemplate=hover_tpl,
                    )
                )
            show_legend = True
        else:
            colorscale = (
                [[0.0, "#DCFCE7"], [0.30, "#FDE047"], [0.65, "#F97316"], [1.0, "#B91C1C"]]
                if metric_col == "stunting_pct"
                else "YlOrRd"
            )
            fig.add_trace(
                go.Choropleth(
                    geojson=geojson,
                    locations=plot_df["provinsi"],
                    featureidkey="properties.provinsi",
                    z=plot_df[metric_col],
                    colorscale=colorscale,
                    colorbar=dict(
                        title=dict(
                            text=f"{metric_label} (%)",
                            side="right",
                            font=dict(size=12, color="#4C1022"),
                        ),
                        thickness=14,
                        len=0.80,
                        x=1.01,
                        xpad=8,
                        bgcolor="rgba(255,255,255,0.88)",
                        bordercolor="#F0D6DC",
                        borderwidth=1,
                    ),
                    showscale=True,
                    showlegend=False,
                    name=metric_label,
                    marker_line_color="#FFFFFF",
                    marker_line_width=1.0,
                    customdata=plot_df[custom_cols].to_numpy(),
                    hovertemplate=hover_tpl,
                )
            )
            show_legend = False
    else:
        show_legend = False

    fig.update_geos(
        visible=False,
        projection_type="mercator",
        lonaxis=dict(range=[94.5, 141.5]),
        lataxis=dict(range=[-11.5, 6.5]),
        bgcolor="rgba(239, 246, 255, 0.55)",
        showframe=True,
        framecolor="#F0D6DC",
        framewidth=1,
    )
    title_mode = "Kategori WHO" if (use_who_discrete and metric_col == "stunting_pct") else "Skala Persentase"
    style_plotly_figure(
        fig,
        title=f"Peta Tematik Indonesia: Sebaran {metric_label} per Provinsi — {title_mode} ({scope_label})",
        height=height,
        show_legend=show_legend,
    )
    fig.update_layout(margin=dict(l=14, r=42, t=60, b=14))
    return fig


def explain_thematic_map(prov_df: pd.DataFrame, metric_col: str, metric_label: str, scope_label: str) -> str:
    """Menghasilkan narasi penjelasan otomatis untuk peta tematik provinsi."""
    if prov_df.empty:
        return "Tidak ada provinsi yang terpilih pada cakupan filter saat ini."
    ordered = prov_df.sort_values(metric_col, ascending=False)
    hi = ordered.iloc[0]
    lo = ordered.iloc[-1]
    mean_v = float(ordered[metric_col].mean())
    extra = ""
    if metric_col == "stunting_pct":
        n_high = int((ordered["stunting_pct"] >= 20.0).sum())
        extra = f" Sebanyak {n_high} dari {len(ordered)} provinsi berada pada kategori Tinggi atau Sangat Tinggi (>= 20%)."
    return (
        f"Pada {scope_label}, rata-rata {metric_label.lower()} lintas {len(ordered)} provinsi tercatat {format_pct_val(mean_v)}. "
        f"Wilayah berwarna paling pekat (tertinggi) adalah {hi['provinsi']} ({format_pct_val(float(hi[metric_col]))}), "
        f"sedangkan terendah berada di {lo['provinsi']} ({format_pct_val(float(lo[metric_col]))}).{extra} "
        "Wilayah abu-abu (Kalimantan Barat & NTT) menandakan data tidak tersedia pada berkas sumber."
    )


def render_thematic_map_section(
    prov_df: pd.DataFrame,
    scope_label: str,
    key_prefix: str,
    indicator_cols: list[str],
    indicator_short: dict[str, str],
    heading: Optional[str] = None,
    height: int = 470,
) -> None:
    """Merender kontrol indikator, mode pewarnaan, peta tematik Indonesia, dan penjelasan otomatis."""
    geojson = load_indonesia_geojson()
    if geojson is None:
        st.caption(
            "Catatan peta: File `data/provinsi.geojson` belum tersedia di folder proyek, "
            "sehingga peta tematik dilewati tanpa membuat koordinat buatan."
        )
        return

    map_indicators = [c for c in indicator_cols if c != "severe_wasting"]
    if heading:
        col_h, col_m1, col_m2 = st.columns([1.3, 1, 1])
        with col_h:
            st.subheader(heading)
    else:
        col_m1, col_m2 = st.columns([1.15, 1])

    with col_m1:
        map_ind = st.selectbox(
            "Indikator Peta Tematik",
            options=map_indicators,
            format_func=lambda c: f"{indicator_short[c]} (%)",
            index=0,
            key=f"{key_prefix}_map_ind",
        )
    with col_m2:
        if map_ind == "stunting":
            color_mode = st.radio(
                "Mode Pewarnaan Peta",
                options=["Skala Kontinu (%)", "Kategori WHO"],
                horizontal=True,
                key=f"{key_prefix}_map_mode",
            )
            use_who = color_mode == "Kategori WHO"
        else:
            st.caption("Mode Pewarnaan Peta: **Skala Kontinu (%)**")
            use_who = False

    metric_col = f"{map_ind}_pct"
    metric_label = indicator_short[map_ind]
    fig_map = build_thematic_map_figure(
        prov_df=prov_df,
        geojson=geojson,
        metric_col=metric_col,
        metric_label=metric_label,
        scope_label=scope_label,
        use_who_discrete=use_who,
        height=height,
    )
    render_chart_with_story(
        fig_map,
        why_text=(
            "Peta tematik (choropleth) memvisualisasikan ketimpangan geografis antarprovinsi di seluruh Indonesia secara spasial, "
            "dengan warna abu-abu untuk provinsi tanpa data di berkas sumber (Kalimantan Barat & NTT)."
        ),
        explain_fn=lambda: explain_thematic_map(prov_df, metric_col, metric_label, scope_label),
        button_key=f"{key_prefix}_map",
    )


@st.cache_data(show_spinner=False)
def _load_chart_icon_b64(path: str) -> str:
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def style_plotly_figure(
    fig: go.Figure,
    title: str,
    x_title: str = "",
    y_title: str = "",
    height: int = 430,
    show_legend: bool = True,
) -> go.Figure:
    """Menerapkan tata letak Plotly yang bersih, konsisten, dan berbahasa Indonesia."""
    fig.update_layout(
        title=dict(
            text=title,
            font=dict(size=15.5, color="#4C1022", family="Plus Jakarta Sans, sans-serif"),
            x=0.0,
            xanchor="left",
        ),
        xaxis_title=x_title,
        yaxis_title=y_title,
        height=height,
        template="plotly_white",
        paper_bgcolor="rgba(255, 255, 255, 0)",
        plot_bgcolor="rgba(255, 253, 254, 0.72)",
        showlegend=show_legend,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1.0,
            font=dict(size=12, color="#334155"),
        ),
        margin=dict(l=55, r=25, t=65, b=50),
        font=dict(color="#1E293B", size=12, family="Plus Jakarta Sans, sans-serif"),
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor="#EBC4CE",
            font_size=12,
            font_color="#0F172A",
        ),
    )
    fig.update_xaxes(gridcolor="#F3E6EA", zerolinecolor="#E8D4DA")
    fig.update_yaxes(gridcolor="#F3E6EA", zerolinecolor="#E8D4DA")
    return fig


def render_insight_banner(text: str) -> None:
    """Menampilkan satu kalimat insight utama di bagian atas setiap halaman."""
    icon_b64 = _load_chart_icon_b64(INSIGHT_ICON_PATH)
    right_icon = (
        f'<img src="data:image/png;base64,{icon_b64}" style="width:34px;height:34px;flex-shrink:0;opacity:0.85;display:block;" alt="" />'
        if icon_b64
        else ""
    )
    st.html(
        f"""
        <div style="
            background: linear-gradient(120deg, rgba(255,245,247,0.95) 0%, rgba(252,231,236,0.95) 100%);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            border: 1.5px solid #F3C4CF;
            border-left: 5px solid #9F3A4B;
            border-radius: 16px;
            padding: 14px 18px;
            margin-bottom: 16px;
            color: #1F2937;
            font-size: 14px;
            line-height: 1.55;
            box-shadow: 0 5px 16px rgba(142, 27, 58, 0.07);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 14px;
        ">
            <div>
                <strong style="color:#8E1B3A;">💡 Insight Utama:</strong> {text}
            </div>
            {right_icon}
        </div>
        """
    )


def render_chart_with_story(
    fig: go.Figure,
    why_text: str,
    explain_fn: Optional[Callable[[], str]] = None,
    button_key: Optional[str] = None,
) -> None:
    """Menampilkan grafik Plotly beserta keterangan 'Mengapa grafik ini?' dan tombol penjelas."""
    st.plotly_chart(fig, width="stretch")
    st.html(
        f'<div class="pb-chart-why"><strong style="color:#8E1B3A;">Mengapa grafik ini?</strong> {why_text}</div>'
    )

    if explain_fn is not None and button_key is not None:
        state_key = f"explain_open_{button_key}"
        if st.button("✨ Jelaskan grafik ini", key=f"btn_{button_key}", type="secondary"):
            st.session_state[state_key] = not st.session_state.get(state_key, False)
        if st.session_state.get(state_key, False):
            explanation = explain_fn()
            st.info(f"**Penjelasan Sobat Pantau:** {explanation}")
