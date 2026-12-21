# baris ini untuk mengimport semua library yang dibutuhkan
import base64
import html
import math
from datetime import timedelta

import pandas as pd
import streamlit as st

from logika import (
    calculate_statistics,
    create_task,
    filter_tasks,
    get_urgency,
    hari_ini,
    next_task_id,
    sort_tasks,
    validate_task_data,
)

st.set_page_config(page_title="CampusFlow", page_icon=":material/school:", layout="wide", initial_sidebar_state="auto")

# ---- SVG Assets (compact 1-baris, bentuk & warna identik) ----
SVG_LOGO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 52" fill="none"><defs><linearGradient id="capGrad" x1="8" y1="6" x2="56" y2="42" gradientUnits="userSpaceOnUse"><stop stop-color="#FFFFFF"/><stop offset="1" stop-color="#A1A1AA"/></linearGradient><linearGradient id="capBase" x1="16" y1="26" x2="48" y2="44" gradientUnits="userSpaceOnUse"><stop stop-color="#52525B"/><stop offset="1" stop-color="#27272A"/></linearGradient></defs><path d="M16 25v11c0 4.5 7.2 8 16 8s16-3.5 16-8V25L32 33 16 25Z" fill="url(#capBase)"/><path d="M4 20 32 7l28 13-28 13L4 20Z" fill="url(#capGrad)"/><path d="M32 10 52 19.5 32 29 12 19.5 32 10Z" fill="#FFFFFF" opacity="0.22"/><path d="M55 21.5v13" stroke="#E4E4E7" stroke-width="2.6" stroke-linecap="round"/><circle cx="55" cy="36.5" r="3.2" fill="#FFFFFF"/></svg>'
SVG_HERO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 460 190" fill="none"><defs><linearGradient id="hillGrad" x1="0" y1="120" x2="460" y2="190" gradientUnits="userSpaceOnUse"><stop stop-color="#27272E" stop-opacity="0.45"/><stop offset="0.55" stop-color="#1E1E24" stop-opacity="0.75"/><stop offset="1" stop-color="#141418" stop-opacity="0.9"/></linearGradient><linearGradient id="hoodieGrad" x1="250" y1="86" x2="320" y2="170" gradientUnits="userSpaceOnUse"><stop stop-color="#3F3F4A"/><stop offset="1" stop-color="#1F1F26"/></linearGradient><linearGradient id="bldGrad" x1="300" y1="40" x2="430" y2="170" gradientUnits="userSpaceOnUse"><stop stop-color="#2A2A32"/><stop offset="1" stop-color="#18181E"/></linearGradient></defs><ellipse cx="145" cy="148" rx="95" ry="42" fill="#1C1C22" opacity="0.7"/><ellipse cx="220" cy="112" rx="68" ry="46" fill="#202028" opacity="0.8"/><circle cx="330" cy="68" r="46" fill="#24242C" opacity="0.65"/><rect x="200" y="96" width="58" height="72" rx="6" fill="#1E1E25"/><rect x="211" y="108" width="9" height="15" rx="3" fill="#3F3F4A"/><rect x="226" y="108" width="9" height="15" rx="3" fill="#3F3F4A"/><rect x="241" y="108" width="9" height="15" rx="3" fill="#52525E"/><rect x="330" y="64" width="66" height="106" rx="6" fill="url(#bldGrad)"/><path d="M326 68 363 40l37 28H326Z" fill="#34343E"/><rect x="342" y="79" width="11" height="18" rx="4" fill="#52525E"/><rect x="358" y="79" width="11" height="18" rx="4" fill="#D4D4D8" opacity="0.8"/><rect x="374" y="79" width="11" height="18" rx="4" fill="#52525E"/><rect x="342" y="108" width="11" height="18" rx="4" fill="#D4D4D8" opacity="0.65"/><rect x="358" y="108" width="11" height="18" rx="4" fill="#3F3F4A"/><rect x="374" y="108" width="11" height="18" rx="4" fill="#52525E"/><rect x="386" y="94" width="44" height="76" rx="6" fill="#202027"/><rect x="396" y="108" width="10" height="15" rx="3" fill="#52525E"/><rect x="412" y="108" width="10" height="15" rx="3" fill="#3F3F4A"/><rect x="433" y="146" width="5" height="24" rx="2.5" fill="#52525B"/><ellipse cx="435.5" cy="133" rx="16" ry="20" fill="#2F3B35"/><ellipse cx="430" cy="128" rx="7" ry="11" fill="#46594F" opacity="0.65"/><path d="M180 62l13 10" stroke="#A1A1AA" stroke-width="4" stroke-linecap="round"/><path d="M196 48l7 15" stroke="#E4E4E7" stroke-width="4" stroke-linecap="round"/><path d="M174 80h15" stroke="#71717A" stroke-width="4" stroke-linecap="round"/><path d="M244 176c2-46 18-76 47-76s44 26 46 76H244Z" fill="url(#hoodieGrad)"/><path d="M254 114c-8 14-16 32-24 44" stroke="#32323D" stroke-width="18" stroke-linecap="round"/><path d="M279 102c3 11 20 11 23 0" fill="#292933"/><rect x="283" y="88" width="16" height="18" rx="7" fill="#E8BEAA"/><path d="M273 72c0-15 11-26 24-26s22 10 22 25c0 17-10 28-23 28s-23-11-23-27Z" fill="#E8BEAA"/><path d="M268 70c-3-16 7-31 24-32 14-1 26 5 30 16 4 10 1 19-4 24-2-9-5-14-11-16-8 4-20 4-28-1-3 5-5 11-4 19-4-2-6-6-7-10Z" fill="#0E0E12"/><circle cx="286" cy="74" r="2.2" fill="#0E0E12"/><circle cx="301" cy="74" r="2.2" fill="#0E0E12"/><path d="M289 83c3 3 7 3 10 0" stroke="#B57260" stroke-width="2" stroke-linecap="round"/><ellipse cx="281" cy="79" rx="3.4" ry="2" fill="#DF8F85" opacity="0.45"/><ellipse cx="306" cy="79" rx="3.4" ry="2" fill="#DF8F85" opacity="0.45"/><path d="M322 119c8 12 10 26 2 35l-24 10" stroke="#2C2C36" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/><circle cx="294" cy="162" r="8" fill="#E8BEAA"/><circle cx="268" cy="158" r="7.5" fill="#E8BEAA"/><path d="M204 123c0-5 4-9 9-9h56c5 0 9 4 10 9l6 44h-75l-6-44Z" fill="#2A2A34"/><path d="M210 121c0-2 2-4 4-4h50c2 0 4 2 4 4l5 40h-58l-5-40Z" fill="#3F3F4C" opacity="0.55"/><circle cx="244" cy="142" r="5" fill="#E4E4E7" opacity="0.8"/><rect x="200" y="164" width="102" height="7" rx="3.5" fill="#18181F"/><path d="M0 184c90-18 190-26 300-22 65 2 120-2 160-12v40H0v-6Z" fill="url(#hillGrad)"/><path d="M0 184c95-15 205-22 330-16 55 2 100-4 130-13" stroke="#52525E" stroke-width="2.6" stroke-linecap="round" opacity="0.65"/></svg>'
SVG_MEGAPHONE = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 84" fill="none"><defs><linearGradient id="mgBody" x1="28" y1="20" x2="88" y2="56" gradientUnits="userSpaceOnUse"><stop stop-color="#71717A"/><stop offset="1" stop-color="#27272A"/></linearGradient><linearGradient id="mgCone" x1="64" y1="14" x2="90" y2="62" gradientUnits="userSpaceOnUse"><stop stop-color="#A1A1AA"/><stop offset="1" stop-color="#3F3F46"/></linearGradient></defs><ellipse cx="60" cy="46" rx="44" ry="26" fill="#23232B" opacity="0.85"/><path d="M22 28l3 5 5 3-5 3-3 5-3-5-5-3 5-3 3-5Z" fill="#71717A"/><path d="M97 19l2 4 4 2-4 2-2 4-2-4-4-2 4-2 2-4Z" fill="#A1A1AA"/><circle cx="96" cy="54" r="3.5" fill="#52525B"/><circle cx="28" cy="58" r="2.8" fill="#52525B"/><rect x="40" y="49" width="11" height="22" rx="5" transform="rotate(-14 40 49)" fill="#3F3F46"/><path d="M32 39 74 16l9 38-45-3a7 7 0 0 1-6-12Z" fill="url(#mgBody)"/><ellipse cx="79" cy="35" rx="9" ry="19.5" transform="rotate(-13 79 35)" fill="url(#mgCone)"/><ellipse cx="81" cy="35" rx="5" ry="12.5" transform="rotate(-13 81 35)" fill="#18181D"/><rect x="27" y="41" width="9" height="12" rx="4" transform="rotate(-13 27 41)" fill="#52525B"/><path d="M93 29c5 1 8 4 8 8" stroke="#E4E4E7" stroke-width="3" stroke-linecap="round"/><path d="M92 38c3 1 5 3 5 5" stroke="#A1A1AA" stroke-width="2.5" stroke-linecap="round"/></svg>'
SVG_EMPTY = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 130 112" fill="none"><ellipse cx="66" cy="58" rx="48" ry="42" fill="#1A1A21"/><path d="M24 62l2.5 5 5 2.5-5 2.5-2.5 5-2.5-5-5-2.5 5-2.5 2.5-5Z" fill="#D4D4D8"/><circle cx="106" cy="36" r="3.5" fill="#52525B"/><path d="M104 72l2 4 4 2-4 2-2 4-2-4-4-2 4-2 2-4Z" fill="#71717A"/><g transform="rotate(-8 66 58)"><rect x="35" y="18" width="60" height="76" rx="11" fill="#3A3A44"/><rect x="42" y="26" width="46" height="60" rx="7" fill="#121217"/><rect x="52" y="12" width="26" height="12" rx="5" fill="#52525B"/><circle cx="65" cy="17" r="2.2" fill="#18181D"/><path d="M51 58l9 9 18-19" stroke="#F4F4F5" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/></g></svg>'
SVG_CLIPBOARD_CLOCK = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 165 130" fill="none"><defs><linearGradient id="cbBack" x1="36" y1="14" x2="112" y2="112" gradientUnits="userSpaceOnUse"><stop stop-color="#3F3F48"/><stop offset="1" stop-color="#202026"/></linearGradient></defs><ellipse cx="86" cy="70" rx="64" ry="50" fill="#1B1B22"/><path d="M138 22l2.5 5 5 2.5-5 2.5-2.5 5-2.5-5-5-2.5 5-2.5 2.5-5Z" fill="#E4E4E7"/><circle cx="28" cy="40" r="3" fill="#52525B"/><path d="M22 108c10-20 26-26 26-26s-2 22-18 32c-4 2-10-1-8-6Z" fill="#2E2E38"/><path d="M35 112c2-12 6-20 11-26" stroke="#71717A" stroke-width="2" stroke-linecap="round"/><rect x="44" y="20" width="76" height="94" rx="12" fill="url(#cbBack)"/><rect x="52" y="28" width="60" height="78" rx="8" fill="#131318"/><rect x="66" y="13" width="32" height="14" rx="6" fill="#52525B"/><circle cx="82" cy="19" r="2.6" fill="#18181D"/><path d="M60 47l3 3 6-6" stroke="#FBBF24" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><rect x="74" y="44" width="29" height="5.5" rx="2.75" fill="#32323D"/><path d="M60 64l3 3 6-6" stroke="#4ADE80" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><rect x="74" y="61" width="29" height="5.5" rx="2.75" fill="#32323D"/><path d="M60 81l3 3 6-6" stroke="#E4E4E7" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><rect x="74" y="78" width="22" height="5.5" rx="2.75" fill="#282832"/><circle cx="122" cy="92" r="26" fill="#14141A" stroke="#E4E4E7" stroke-width="3.6"/><circle cx="122" cy="92" r="19" fill="#1E1E26"/><path d="M122 80v12l8 5" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="122" cy="92" r="2.8" fill="#FFFFFF"/></svg>'

ICONS = {
    "hourglass": "<path d='M5 22h14M5 2h14M17 22v-4.172a2 2 0 0 0-.586-1.414L12 12l-4.414 4.414A2 2 0 0 0 7 17.828V22M7 2v4.172a2 2 0 0 0 .586 1.414L12 12l4.414-4.414A2 2 0 0 0 17 6.172V2'/>",
    "loader": "<path d='M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83'/>",
    "check_circle": "<circle cx='12' cy='12' r='9'/><path d='m9 12 2 2 4-4'/>",
    "landmark": "<line x1='3' y1='22' x2='21' y2='22'/><line x1='6' y1='18' x2='6' y2='11'/><line x1='10' y1='18' x2='10' y2='11'/><line x1='14' y1='18' x2='14' y2='11'/><line x1='18' y1='18' x2='18' y2='11'/><polygon points='12 2 20 7 4 7'/>",
    "book_open": "<path d='M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z'/><path d='M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z'/>",
    "calendar": "<rect x='3' y='5' width='18' height='16' rx='2'/><path d='M16 3v4M8 3v4M3 10h18'/>",
    "clock": "<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>",
    "flame": "<path d='M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.38-.5-2-1-3-1.072-2.143-.224-4.054 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.153.433-2.294 1-3a2.5 2.5 0 0 0 2.5 2.5z'/>",
    "trending_up": "<polyline points='22 7 13.5 15.5 8.5 10.5 2 17'/><polyline points='16 7 22 7 22 13'/>",
    "pin": "<path d='M12 17v5'/><path d='M9 10.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H8a2 2 0 0 0 0 4 1 1 0 0 1 1 1z'/>",
    "lightbulb": "<path d='M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5'/><path d='M9 18h6'/><path d='M10 22h4'/>",
    "message_circle": "<path d='M7.9 20A9 9 0 1 0 4 16.1L2 22Z'/>",
    "hand": "<path d='M18 11V6a2 2 0 0 0-4 0v5'/><path d='M14 10V4a2 2 0 0 0-4 0v6'/><path d='M10 10.5V6a2 2 0 0 0-4 0v8'/><path d='M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15'/>",
}

# ---- Konfigurasi & Konstanta ----
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
STATUS_LIST = ["Belum mulai", "Dikerjakan", "Selesai"]
PRIORITIES = ["Tinggi", "Sedang", "Rendah"]
CATEGORIES = ["Akademik", "Organisasi"]
STATUS_STYLE = {"Belum mulai": ("#A1A1AA", "hourglass"), "Dikerjakan": ("#60A5FA", "loader"), "Selesai": ("#4ADE80", "check_circle")}
URGENCY_COLOR = {"Terlambat": "#F87171", "Sangat mendesak": "#FB923C", "Mendesak": "#FBBF24", "Perlu perhatian": "#A78BFA", "Normal": "#2DD4BF", "Selesai": "#4ADE80"}
PRIORITY_COLOR = {"Tinggi": "#F87171", "Sedang": "#FBBF24", "Rendah": "#2DD4BF"}

SVG_OPEN = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'"
STROKE_ATTR = "fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'"
NAV_CONFIG = [
    ("Dashboard", "nav_dashboard",
     f"{SVG_OPEN} {STROKE_ATTR.format(c='#8E8E9E', w=2)}><path d='M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6h-6v6H4a1 1 0 0 1-1-1v-9.5Z'/></svg>",
     f"{SVG_OPEN} fill='#FFFFFF'><path d='M12 3 3 10.2V20a1 1 0 0 0 1 1h5.5v-6h5v6H20a1 1 0 0 0 1-1v-9.8L12 3Z'/></svg>"),
    ("Tambah Tugas", "nav_add",
     f"{SVG_OPEN} {STROKE_ATTR.format(c='#8E8E9E', w=2)}><path d='M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z'/><path d='M12 11v6M9 14h6'/></svg>",
     f"{SVG_OPEN} {STROKE_ATTR.format(c='#FFFFFF', w=2.2)}><path d='M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z'/><path d='M12 11v6M9 14h6'/></svg>"),
    ("Daftar & Kelola", "nav_list",
     f"{SVG_OPEN} {STROKE_ATTR.format(c='#8E8E9E', w=2)}><rect x='4' y='4' width='16' height='16' rx='3'/><path d='M8 9h8M8 13h8M8 17h5'/></svg>",
     f"{SVG_OPEN} {STROKE_ATTR.format(c='#FFFFFF', w=2.2)}><rect x='4' y='4' width='16' height='16' rx='3'/><path d='M8 9h8M8 13h8M8 17h5'/></svg>"),
    ("Analisis", "nav_analysis",
     f"{SVG_OPEN} {STROKE_ATTR.format(c='#8E8E9E', w=2)}><path d='M5 20v-7M12 20V5M19 20v-10'/></svg>",
     f"{SVG_OPEN} {STROKE_ATTR.format(c='#FFFFFF', w=2.2)}><path d='M5 20v-7M12 20V5M19 20v-10'/></svg>"),
]


def svg_data_uri(svg_markup):
    return f"data:image/svg+xml;base64,{base64.b64encode(svg_markup.strip().encode('utf-8')).decode('ascii')}"


def svg_img(svg_markup, alt="", style=""):
    style_attr = f' style="{style}"' if style else ""
    return f'<img src="{svg_data_uri(svg_markup)}" alt="{html.escape(alt)}"{style_attr}/>'


def svg_icon(name, color="#E4E4E7", size=15, style=""):
    svg = (
        f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' "
        f"fill='none' stroke='{color}' stroke-width='2' "
        f"stroke-linecap='round' stroke-linejoin='round'>{ICONS[name]}</svg>"
    )
    base_style = f"width:{size}px;height:{size}px;display:inline-block;flex-shrink:0;"
    return svg_img(svg, alt="", style=f"{base_style}{style}")


def build_css():
    nav_icons = "\n".join(
        f'[data-testid="stSidebar"] div.st-key-{key} button {{ background-image: url("{svg_data_uri(icon)}") !important; }}\n'
        f'[data-testid="stSidebar"] div.st-key-{key} button:is([kind="primary"], [data-testid="stBaseButton-primary"]) {{ background-image: url("{svg_data_uri(active)}") !important; }}'
        for _, key, icon, active in NAV_CONFIG
    )
    return f"<style>\n{BASE_CSS}\n{nav_icons}\n{EXTRA_CSS}\n{MOBILE_CSS}\n</style>"


BASE_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root { --bg:#08080A; --surface:#121217; --surface-2:#191921; --surface-hover:#22222C; --border:#24242E; --border-strong:#343442; --text:#F4F4F5; --text-2:#C4C4CE; --muted:#8E8E9E; --shadow:0 10px 28px rgba(0,0,0,0.45); }
html, body, .stApp, [class*="css"], button, input, textarea { font-family:'Plus Jakarta Sans',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif; color:var(--text); }
[data-testid="stAppViewContainer"] { background:radial-gradient(circle at 86% 6%,#181822 0%,#09090D 40%,#060608 100%); color:var(--text); }
[data-testid="stHeader"] { background:transparent !important; }
[data-testid="stSidebarCollapseButton"] svg, [data-testid="collapsedControl"] svg, button[kind="header"] svg { fill:var(--text-2) !important; color:var(--text-2) !important; }
#MainMenu, footer { visibility:hidden; }
.block-container { padding-top:1.5rem !important; padding-bottom:2.5rem !important; max-width:1180px !important; }
hr { border-color:var(--border) !important; margin:1.4rem 0 !important; }
.stCaption, [data-testid="stCaptionContainer"] p { color:var(--muted) !important; }
[data-testid="stSidebar"] { background:#0C0C11 !important; border-right:1px solid var(--border); box-shadow:4px 0 28px rgba(0,0,0,0.48); }
[data-testid="stSidebarHeader"] { padding:0.85rem 1rem 0.4rem 1rem !important; min-height:0 !important; height:auto !important; }
[data-testid="stSidebarUserContent"] { padding:0.45rem 1.25rem 1.85rem 1.25rem !important; }
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap:0.65rem !important; }
.sb-brand { display:flex; align-items:center; gap:12px; padding:6px 2px 18px 2px; margin-bottom:4px; border-bottom:1px solid var(--border); }
.sb-brand img { width:40px; height:auto; flex-shrink:0; display:block; }
.sb-title { font-size:1.2rem; font-weight:800; color:var(--text); line-height:1.15; letter-spacing:-0.02em; }
.sb-sub { font-size:0.74rem; color:var(--muted); margin-top:3px; }
.sb-section { font-size:0.68rem; font-weight:700; text-transform:uppercase; letter-spacing:0.1em; color:var(--muted); padding:12px 4px 2px 4px; margin:0; }
.sb-card { border-radius:16px; padding:15px 15px 14px 15px; background:var(--surface); border:1px solid var(--border); margin:2px 0; }
.sb-card-head { display:flex; justify-content:space-between; align-items:center; font-size:0.84rem; font-weight:700; color:var(--text); margin-bottom:10px; }
.sb-pct { font-size:0.72rem; font-weight:800; color:#09090B; background:#F4F4F5; padding:2px 9px; border-radius:999px; }
.sb-metrics { display:grid; grid-template-columns:1fr 1fr; gap:10px; margin-top:12px; }
.sb-metric { padding:9px 8px; border-radius:11px; background:var(--surface-2); border:1px solid var(--border); text-align:center; }
.sb-metric b { display:block; font-size:0.96rem; line-height:1.2; color:var(--text); }
.sb-metric span { font-size:0.7rem; color:var(--muted); }
.sb-metric.warn { border-color:rgba(248,113,113,0.35); background:rgba(239,68,68,0.1); }
.sb-metric.warn b { color:#F87171; }
.sb-promo { display:flex; align-items:center; gap:12px; background:linear-gradient(180deg,#171720 0%,#111117 100%); border:1px solid var(--border); border-radius:16px; padding:13px 14px; margin-top:10px; }
.sb-promo img { width:54px; height:auto; flex-shrink:0; display:block; }
.sb-promo p { font-size:0.77rem; font-weight:600; color:var(--text-2); margin:0; line-height:1.45; }
.sb-foot { margin-top:14px; padding-top:14px; border-top:1px solid var(--border); font-size:0.72rem; line-height:1.5; color:var(--muted); text-align:center; }
.hero { position:relative; overflow:hidden; background:linear-gradient(108deg,#101016 0%,#16161F 60%,#1E1E2A 100%); border:1px solid var(--border); border-radius:22px; padding:16px 24px 0 28px; margin-bottom:20px; display:flex; justify-content:space-between; align-items:flex-end; gap:18px; box-shadow:var(--shadow); }
.hero-text { padding:18px 0 28px 0; max-width:560px; z-index:2; }
.hero-date { font-size:0.74rem; font-weight:700; letter-spacing:0.09em; text-transform:uppercase; color:var(--muted); margin-bottom:6px; }
.hero-text h1 { margin:0; font-size:1.95rem; font-weight:800; color:var(--text); letter-spacing:-0.025em; line-height:1.18; padding:0; }
.hero-text p { margin:8px 0 0; color:var(--text-2); font-size:0.96rem; }
.hero-art { width:340px; max-width:44%; flex-shrink:0; margin-bottom:-4px; }
.hero-art img { width:100%; height:auto; display:block; }
@media (max-width:820px) { .hero { flex-direction:column; align-items:flex-start; padding:20px 20px 0 20px; } .hero-art { max-width:100%; width:280px; align-self:flex-end; } }
.subhead { background:linear-gradient(110deg,#111117 0%,#191924 100%); border:1px solid var(--border); border-radius:20px; padding:20px 26px; margin-bottom:20px; box-shadow:var(--shadow); display:flex; justify-content:space-between; align-items:center; gap:12px; flex-wrap:wrap; }
.subhead h2 { margin:0; font-size:1.45rem; font-weight:800; color:var(--text); letter-spacing:-0.02em; }
.subhead p { margin:4px 0 0; font-size:0.9rem; color:var(--muted); }
.subhead-date { font-size:0.76rem; font-weight:700; color:var(--text-2); background:var(--surface-2); border:1px solid var(--border-strong); border-radius:999px; padding:5px 13px; white-space:nowrap; }
.stat { border-radius:18px; padding:18px 20px; background:var(--surface); border:1px solid var(--border); border-left:4px solid var(--c); box-shadow:var(--shadow); }
.stat .label { font-size:0.74rem; font-weight:700; color:var(--muted); text-transform:uppercase; letter-spacing:0.06em; }
.stat .value { font-size:2rem; font-weight:800; line-height:1.25; color:var(--c); font-variant-numeric:tabular-nums; }
.stat .sub { font-size:0.78rem; color:var(--muted); }
.task-card { border-radius:16px; padding:15px 18px; background:var(--surface); border:1px solid var(--border); border-left:4px solid var(--accent); margin-bottom:10px; }
[class*="st-key-card_"] .task-card { background:transparent; border:none; border-left:4px solid var(--accent); border-radius:6px; padding:2px 4px 2px 14px; margin-bottom:12px; }
.tc-top { display:flex; justify-content:space-between; align-items:flex-start; gap:10px; }
.tc-title { font-weight:700; font-size:1rem; color:var(--text); }
.tc-title.done { text-decoration:line-through; color:var(--muted); }
.tc-meta { display:flex; align-items:center; flex-wrap:wrap; gap:6px 10px; font-size:0.84rem; color:var(--text-2); margin:6px 0 10px; }
.tc-meta-item { display:inline-flex; align-items:center; gap:5px; }
.tc-meta-sep { color:var(--muted); opacity:0.55; }
.badge { display:inline-flex; align-items:center; gap:5px; padding:3px 10px; border-radius:999px; font-size:0.72rem; font-weight:700; color:var(--c); background:color-mix(in srgb,var(--c) 14%,transparent); border:1px solid color-mix(in srgb,var(--c) 32%,transparent); margin-right:6px; margin-top:2px; white-space:nowrap; }
.panel { border-radius:18px; padding:18px 20px; margin-bottom:14px; background:var(--surface); border:1px solid var(--border); box-shadow:var(--shadow); }
.panel h4 { display:flex; align-items:center; gap:8px; margin:0 0 12px; font-size:0.94rem; font-weight:700; color:var(--text); }
.pbar { height:10px; border-radius:999px; background:#23232E; overflow:hidden; }
.pbar > div { height:100%; border-radius:999px; background:linear-gradient(90deg,#E4E4E7,#4ADE80); }
.mini-row { display:flex; justify-content:space-between; align-items:center; font-size:0.85rem; color:var(--text-2); padding:5px 0; border-bottom:1px solid rgba(255,255,255,0.05); }
.mini-row:last-child { border-bottom:none; padding-bottom:0; }
.mini-row b { color:var(--text); }
.mini-label { display:inline-flex; align-items:center; gap:7px; }
.empty { text-align:center; padding:34px 20px; border-radius:20px; border:1px dashed var(--border-strong); background:var(--surface); }
.empty img { width:112px; height:auto; display:block; margin:0 auto 8px auto; }
.empty b { color:var(--text); font-size:1.02rem; }
.empty span { display:block; margin-top:4px; color:var(--muted); font-size:0.88rem; }
.section-title { display:flex; align-items:center; gap:8px; font-size:1.08rem; font-weight:800; color:var(--text); margin:18px 0 12px; }
[class*="st-key-card_"] { background:var(--surface) !important; border:1px solid var(--border) !important; border-radius:18px !important; padding:1rem 1.15rem !important; box-shadow:var(--shadow) !important; }
[data-testid="stForm"] { background:var(--surface) !important; border:1px solid var(--border) !important; border-radius:18px !important; padding:1.25rem 1.35rem !important; box-shadow:var(--shadow) !important; }
[data-testid="stWidgetLabel"] label p { font-size:0.82rem !important; font-weight:700 !important; color:var(--text-2) !important; }
div[data-baseweb="input"], div[data-baseweb="base-input"] { background-color:var(--surface-2) !important; border-color:var(--border-strong) !important; border-radius:12px !important; }
.stTextInput input, .stDateInput input, .stNumberInput input { border-radius:12px !important; border-color:var(--border-strong) !important; background-color:var(--surface-2) !important; color:var(--text) !important; caret-color:#FFFFFF !important; }
.stTextInput input::placeholder { color:#6B6B7D !important; }
.stNumberInput button { background:var(--surface-2) !important; color:var(--text) !important; border-color:var(--border-strong) !important; }
.stNumberInput button:hover { background:var(--surface-hover) !important; }
.stDateInput svg, div[data-baseweb="select"] svg { fill:var(--text-2) !important; }
div[data-baseweb="select"] > div { border-radius:12px !important; border-color:var(--border-strong) !important; background:var(--surface-2) !important; color:var(--text) !important; }
div[data-baseweb="select"] *, div[data-baseweb="select"] input { color:var(--text) !important; }
div[data-baseweb="popover"], [data-testid="stPopoverBody"], ul[role="listbox"] { background:#14141C !important; border:1px solid var(--border-strong) !important; border-radius:14px !important; color:var(--text) !important; }
li[role="option"] { background:#14141C !important; color:var(--text-2) !important; }
li[role="option"]:hover, li[role="option"][aria-selected="true"] { background:#242432 !important; color:#FFFFFF !important; }
div[data-testid="stRadio"] label p, div[data-testid="stToggle"] label p { color:var(--text-2) !important; }
.stButton > button, .stDownloadButton > button, .stFormSubmitButton > button, [data-testid="stPopover"] button { border-radius:12px !important; font-weight:700 !important; font-size:0.85rem !important; transition:0.15s ease !important; }
button:is([kind="primary"],[data-testid="stBaseButton-primary"],[kind="primaryFormSubmit"],[data-testid="stBaseButton-primaryFormSubmit"]) { background:#F4F4F5 !important; border:1px solid #F4F4F5 !important; color:#09090B !important; }
button:is([kind="primary"],[data-testid="stBaseButton-primary"],[kind="primaryFormSubmit"],[data-testid="stBaseButton-primaryFormSubmit"]) :is(p, [data-testid="stIconMaterial"]) { color:#09090B !important; }
button:is([kind="primary"],[data-testid="stBaseButton-primary"],[kind="primaryFormSubmit"],[data-testid="stBaseButton-primaryFormSubmit"]):hover { background:#E4E4E7 !important; border-color:#E4E4E7 !important; }
button:is([kind="secondary"],[data-testid="stBaseButton-secondary"],[kind="secondaryFormSubmit"],[data-testid="stBaseButton-secondaryFormSubmit"]) { background:var(--surface-2) !important; border:1px solid var(--border-strong) !important; color:var(--text-2) !important; }
button:is([kind="secondary"],[data-testid="stBaseButton-secondary"],[kind="secondaryFormSubmit"],[data-testid="stBaseButton-secondaryFormSubmit"]) :is(p, [data-testid="stIconMaterial"]) { color:var(--text-2) !important; }
button:is([kind="secondary"],[data-testid="stBaseButton-secondary"],[kind="secondaryFormSubmit"],[data-testid="stBaseButton-secondaryFormSubmit"]):hover { background:var(--surface-hover) !important; border-color:#525266 !important; color:#FFFFFF !important; }
button:is([kind="secondary"],[data-testid="stBaseButton-secondary"],[kind="secondaryFormSubmit"],[data-testid="stBaseButton-secondaryFormSubmit"]):hover :is(p, [data-testid="stIconMaterial"]) { color:#FFFFFF !important; }
[data-testid="stPopover"] button [data-testid="stIconMaterial"] { color:inherit !important; }
[data-testid="stSidebar"] :is(.stButton > button, .stDownloadButton > button, [data-testid="stPopover"], [data-testid="stPopover"] > div, [data-testid="stPopover"] button) { width:100% !important; }
[data-testid="stSidebar"] :is(.stButton > button, .stDownloadButton > button, [data-testid="stPopover"] button) { justify-content:flex-start !important; min-height:42px !important; padding:0.55rem 0.95rem !important; text-align:left !important; }
.st-key-cf_sidebar_nav, .st-key-cf_sidebar_nav [data-testid="stVerticalBlock"] { gap:0.42rem !important; }
[data-testid="stSidebar"] div[class*="st-key-nav_"] { margin:0 !important; padding:0 !important; }
[data-testid="stSidebar"] div[class*="st-key-nav_"] button, [data-testid="stSidebar"] div[class*="st-key-nav_"] button:is([kind="secondary"], [data-testid="stBaseButton-secondary"]) { display:flex !important; align-items:center !important; justify-content:flex-start !important; width:100% !important; min-height:44px !important; padding:10px 14px 10px 44px !important; border-radius:13px !important; border:1px solid transparent !important; background-color:transparent !important; background-repeat:no-repeat !important; background-position:14px center !important; background-size:18px 18px !important; box-shadow:none !important; text-align:left !important; }
[data-testid="stSidebar"] div[class*="st-key-nav_"] button > div { display:flex !important; justify-content:flex-start !important; width:100% !important; }
[data-testid="stSidebar"] div[class*="st-key-nav_"] button p { font-size:0.88rem !important; font-weight:600 !important; color:#9A9AAB !important; margin:0 !important; white-space:nowrap !important; }
[data-testid="stSidebar"] div[class*="st-key-nav_"] button:hover, [data-testid="stSidebar"] div[class*="st-key-nav_"] button:is([kind="secondary"], [data-testid="stBaseButton-secondary"]):hover { background-color:#171720 !important; border-color:var(--border) !important; }
[data-testid="stSidebar"] div[class*="st-key-nav_"] button:hover p { color:#F4F4F5 !important; }
[data-testid="stSidebar"] div[class*="st-key-nav_"] button:is([kind="primary"], [data-testid="stBaseButton-primary"]) { background-color:#1F1F2A !important; border:1px solid #353545 !important; box-shadow:none !important; }
[data-testid="stSidebar"] div[class*="st-key-nav_"] button:is([kind="primary"], [data-testid="stBaseButton-primary"]) p { color:#FFFFFF !important; font-weight:700 !important; }
"""
EXTRA_CSS = """
[data-testid="stAlert"] { border-radius:14px !important; }
.cf-footer { margin-top:28px; padding-top:14px; border-top:1px solid var(--border); display:flex; justify-content:space-between; flex-wrap:wrap; gap:8px; font-size:0.78rem; color:var(--muted); }
"""

MOBILE_CSS = """
.st-key-cf_mobile_nav { display:none !important; }
@media (max-width:640px) {
  .block-container { padding:3.6rem 0.9rem 2rem !important; }
  .st-key-cf_mobile_nav { display:grid !important; grid-template-columns:1fr 1fr; gap:0.5rem !important; }
  .st-key-cf_mobile_nav > div, .st-key-cf_mobile_nav button { width:100% !important; min-height:44px; }
  .hero { padding:4px 18px !important; border-radius:18px; }
  .hero-art { display:none; }
  .hero-text { padding:14px 0; }
  .hero-text h1 { font-size:1.45rem; }
  .subhead { padding:16px 18px; }
  .subhead h2 { font-size:1.2rem; }
  [class*="st-key-card_"] { padding:0.8rem !important; }
  .tc-meta-sep { display:none; }
  .st-key-cf_stats [data-testid="stHorizontalBlock"], [class*="st-key-card_"] [data-testid="stHorizontalBlock"] { flex-direction:row !important; flex-wrap:wrap !important; gap:0.6rem !important; }
  .st-key-cf_stats [data-testid="stColumn"], [class*="st-key-card_"] [data-testid="stColumn"] { flex:1 1 calc(50% - 0.6rem) !important; width:auto !important; min-width:calc(50% - 0.6rem) !important; }
  .stat { padding:12px 14px; }
  .st-key-cf_stats [data-testid="stMarkdownContainer"] { margin-bottom:0 !important; }
  [data-testid="stHeader"] { background:#0A0A0E !important; }
  .stat .value { font-size:1.6rem; }
  input, textarea { font-size:16px !important; }
}
"""


# ---- Helper UI & Data ----
def render_html(markup):
    st.markdown("\n".join(line.strip() for line in markup.splitlines() if line.strip()), unsafe_allow_html=True)


def make_container(border=True, key=None):
    if key is not None:
        try:
            return st.container(border=border, key=key)
        except TypeError:
            pass
    try:
        return st.container(border=border)
    except TypeError:
        return st.container()


def navigate_to(page_name):
    st.session_state.nav_page = page_name


def flash(message):
    st.session_state.notice = message
    st.rerun()


def fmt_date(d):
    return f"{d.day} {BULAN[d.month - 1][:3]} {d.year}"


def today_label():
    t = hari_ini()
    return f"{HARI[t.weekday()]}, {t.day} {BULAN[t.month - 1]} {t.year}"


def relative_deadline(task):
    if task.status == "Selesai":
        return "selesai"
    rem = task.days_remaining()
    if rem < 0:
        return f"terlambat {-rem} hari"
    return {0: "hari ini", 1: "besok"}.get(rem, f"{rem} hari lagi")


def badge(text, color, icon=None):
    icon_html = svg_icon(icon, color, 12) if icon else ""
    return f'<span class="badge" style="--c:{color}">{icon_html}{html.escape(text)}</span>'


def stat_card(label, value, sub, color):
    return f'<div class="stat" style="--c:{color}"><div class="label">{label}</div><div class="value">{value}</div><div class="sub">{sub}</div></div>'


def build_progress_ring(pct, size=124, stroke=11):
    pct_clamped = max(0.0, min(100.0, float(pct)))
    radius = (size - stroke) / 2
    circ = 2 * math.pi * radius
    offset = circ * (1 - pct_clamped / 100.0)
    c = size / 2
    arc = (
        f'<circle cx="{c}" cy="{c}" r="{radius}" fill="none" stroke="url(#ringGrad)" '
        f'stroke-width="{stroke}" stroke-linecap="round" stroke-dasharray="{circ:.2f}" '
        f'stroke-dashoffset="{offset:.2f}" transform="rotate(-90 {c} {c})"/>'
        if pct_clamped > 0 else ""
    )
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">'
        '<defs><linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#4ADE80"/>'
        f'</linearGradient></defs><circle cx="{c}" cy="{c}" r="{radius}" fill="none" stroke="#252532" stroke-width="{stroke}"/>'
        f'{arc}<text x="50%" y="53%" dominant-baseline="middle" text-anchor="middle" fill="#F4F4F5" '
        f'font-family="Plus Jakarta Sans, sans-serif" font-size="24" font-weight="800">{pct_clamped:.0f}%</text></svg>'
    )
    return svg_img(svg, alt=f"Progres {pct_clamped:.0f}%", style=f"width:{size}px;height:{size}px;display:block;margin:6px auto 4px;")


def render_task_card(task):
    urgency = get_urgency(task)
    accent = URGENCY_COLOR.get(urgency, "#A1A1AA")
    s_color, s_icon = STATUS_STYLE[task.status]
    cat = task.category_name()
    cat_icon, cat_color = ("landmark", "#4ADE80") if cat == "Organisasi" else ("book_open", "#E4E4E7")
    title_cls = "tc-title done" if task.status == "Selesai" else "tc-title"
    render_html(f"""
<div class="task-card" style="--accent:{accent}">
  <div class="tc-top"><div class="{title_cls}">{html.escape(task.title)}</div>{badge(urgency, accent)}</div>
  <div class="tc-meta">
    <span class="tc-meta-item">{svg_icon(cat_icon, cat_color, 14)}{html.escape(task.course)}</span>
    <span class="tc-meta-sep">·</span>
    <span class="tc-meta-item">{svg_icon("calendar", "#8E8E9E", 14)}{fmt_date(task.deadline)} ({relative_deadline(task)})</span>
    <span class="tc-meta-sep">·</span>
    <span class="tc-meta-item">{svg_icon("clock", "#8E8E9E", 14)}{task.estimated_hours:g} jam</span>
  </div>
  <div>{badge(task.status, s_color, icon=s_icon)}{badge(f"Prioritas {task.priority}", PRIORITY_COLOR.get(task.priority, "#A1A1AA"))}{badge(cat, cat_color)}</div>
</div>""")


def hero(title, subtitle, icon=None):
    icon_html = svg_icon(icon, "#E4E4E7", 26, style="vertical-align:-4px;margin-left:8px;") if icon else ""
    render_html(f'<div class="hero"><div class="hero-text"><div class="hero-date">{today_label()}</div><h1>{title}{icon_html}</h1><p>{subtitle}</p></div><div class="hero-art">{svg_img(SVG_HERO, alt="Ilustrasi mahasiswa")}</div></div>')


def subhead(title, subtitle):
    render_html(f'<div class="subhead"><div><h2>{title}</h2><p>{subtitle}</p></div><div class="subhead-date">{today_label()}</div></div>')


def empty_state(message, art=SVG_EMPTY):
    render_html(f'<div class="empty">{svg_img(art, alt="Belum ada tugas")}<b>Belum ada tugas</b><span>{message}</span></div>')


def tasks_to_dataframe(tasks):
    return pd.DataFrame([t.to_dict() for t in tasks])


def build_validated_task(title, course, deadline, priority, hours, category, task_id=None, status=None):
    if deadline is None:
        raise ValueError("Pilih tanggal deadline terlebih dahulu.")
    d = validate_task_data(title, course, deadline.isoformat(), priority, hours, category)
    args = (
        next_task_id(st.session_state.tasks) if task_id is None else task_id,
        d["title"], d["course"], d["deadline"], d["priority"], d["estimated_hours"], d["category"],
    )
    return create_task(*args) if status is None else create_task(*args, status)


def load_sample_data():
    today = hari_ini()
    samples = [
        ("Laporan Praktikum Algoritma", "Dasar-Dasar Pemrograman", today + timedelta(days=1), "Tinggi", 3, "Akademik", "Dikerjakan"),
        ("Makalah Etika Profesi", "Etika Profesi", today + timedelta(days=5), "Sedang", 4, "Akademik", "Belum mulai"),
        ("Kuis Kalkulus Bab 3", "Kalkulus", today - timedelta(days=1), "Tinggi", 2, "Akademik", "Belum mulai"),
        ("Rapat Panitia Orientasi", "BEM Fakultas", today + timedelta(days=2), "Sedang", 1.5, "Organisasi", "Belum mulai"),
        ("Desain Poster Seminar", "BEM Fakultas", today + timedelta(days=9), "Rendah", 3, "Organisasi", "Selesai"),
    ]
    for row in samples:
        st.session_state.tasks.append(create_task(next_task_id(st.session_state.tasks), *row))
    flash("Data contoh berhasil ditambahkan.")


# ---- State & Style Init ----
for k, v in (("tasks", []), ("notice", ""), ("nav_page", "Dashboard"), ("form_id", 0)):
    st.session_state.setdefault(k, v)

st.markdown(build_css(), unsafe_allow_html=True)
if st.session_state.notice:
    st.toast(st.session_state.notice, icon=":material/check_circle:")
    st.session_state.notice = ""

# ---- Sidebar ----
with st.sidebar:
    render_html(f'<div class="sb-brand">{svg_img(SVG_LOGO, alt="Logo CampusFlow")}<div><div class="sb-title">CampusFlow</div><div class="sb-sub">Workspace tugas kuliah</div></div></div><div class="sb-section">Menu</div>')
    with make_container(border=False, key="cf_sidebar_nav"):
        for nav_label, nav_key, _, _ in NAV_CONFIG:
            with make_container(border=False, key=nav_key):
                st.button(
                    nav_label,
                    key=f"btn_{nav_key}",
                    type="primary" if st.session_state.nav_page == nav_label else "secondary",
                    width="stretch",
                    on_click=navigate_to,
                    args=(nav_label,),
                )
    page = st.session_state.nav_page

    side_stats = calculate_statistics(st.session_state.tasks)
    overdue_cls = " warn" if side_stats["overdue"] > 0 else ""
    rate = side_stats["completion_rate"]
    render_html(f"""
<div class="sb-section">Ringkasan</div>
<div class="sb-card">
  <div class="sb-card-head"><span>Progres kamu</span><span class="sb-pct">{rate:.0f}%</span></div>
  <div class="pbar"><div style="width:{rate:.0f}%"></div></div>
  <div class="sb-metrics">
    <div class="sb-metric"><b>{side_stats["completed"]}/{side_stats["total"]}</b><span>Selesai</span></div>
    <div class="sb-metric{overdue_cls}"><b>{side_stats["overdue"]}</b><span>Terlambat</span></div>
  </div>
</div>
<div class="sb-promo">{svg_img(SVG_MEGAPHONE, alt="Semangat")}<p>Tetap konsisten selesaikan tugas satu per satu.</p></div>
<div class="sb-section">Aksi</div>""")

    if st.button("Isi data contoh", icon=":material/auto_awesome:", width="stretch"):
        load_sample_data()
    if st.session_state.tasks:
        csv_data = tasks_to_dataframe(sort_tasks(st.session_state.tasks)).to_csv(index=False).encode("utf-8")
        st.download_button("Ekspor ke CSV", csv_data, "campusflow_tugas.csv", "text/csv", icon=":material/download:", width="stretch")
        with st.popover("Hapus semua data", icon=":material/delete:", width="stretch"):
            st.write("Semua tugas akan dihapus. Yakin?")
            if st.button("Ya, hapus semua", type="primary", width="stretch"):
                st.session_state.tasks = []
                flash("Semua tugas dihapus.")
    render_html('<div class="sb-foot">Data tersimpan selama sesi browser aktif. Refresh penuh dapat menghapus data.</div>')


# ---- Halaman ----
def dashboard():
    tasks = st.session_state.tasks
    stats = calculate_statistics(tasks)
    hero("Halo, semangat kuliahnya!", "Ringkasan tugas, deadline, dan progres belajarmu hari ini.", icon="hand")

    cards = [
        ("Total tugas", stats["total"], "semua aktivitas", "#E4E4E7"),
        ("Selesai", stats["completed"], f'{stats["completion_rate"]:.0f}% dari total', "#4ADE80"),
        ("Belum selesai", stats["pending"] + stats["in_progress"], f'{stats["in_progress"]} sedang dikerjakan', "#60A5FA"),
        ("Terlambat", stats["overdue"], "perlu segera dicek", "#F87171"),
    ]
    with st.container(key="cf_stats"):
        for col, card in zip(st.columns(4), cards):
            col.markdown(stat_card(*card), unsafe_allow_html=True)

    if not tasks:
        st.write("")
        empty_state("Mulai dengan menambah tugas baru atau muat data contoh untuk mencoba.", art=SVG_CLIPBOARD_CLOCK)
        st.write("")
        _, b1, b2, _ = st.columns([1.2, 1.3, 1.3, 1.2])
        b1.button("Tambah Tugas", type="primary", icon=":material/add:", width="stretch", on_click=navigate_to, args=("Tambah Tugas",))
        if b2.button("Isi data contoh", key="dash_sample", icon=":material/auto_awesome:", width="stretch"):
            load_sample_data()
        return

    st.write("")
    left, right = st.columns([2, 1], gap="large")
    ordered = [t for t in sort_tasks(tasks) if t.status != "Selesai"]
    urgent = [t for t in ordered if t.days_remaining() <= 3]
    upcoming = [t for t in ordered if t.days_remaining() > 3][:4]

    with left:
        render_html(f'<div class="section-title">{svg_icon("flame", "#FB923C", 18)}Perlu perhatian</div>')
        if urgent:
            for task in urgent:
                render_task_card(task)
        else:
            st.success("Tidak ada tugas dengan deadline dalam tiga hari ke depan.", icon=":material/check_circle:")
        if upcoming:
            render_html(f'<div class="section-title">{svg_icon("calendar", "#A1A1AA", 18)}Akan datang</div>')
            for task in upcoming:
                render_task_card(task)

    with right:
        remaining_hours = sum(t.estimated_hours for t in ordered)
        render_html(f"""
<div class="panel">
  <h4>{svg_icon("trending_up", "#4ADE80", 16)}Progres penyelesaian</h4>
  {build_progress_ring(stats["completion_rate"])}
  <div style="text-align:center;margin-top:8px;font-size:.86rem;color:#C4C4CE;">
    <b style="color:#F4F4F5;">{stats["completed"]}</b> dari <b style="color:#F4F4F5;">{stats["total"]}</b> tugas selesai
  </div>
</div>
<div class="panel">
  <h4>{svg_icon("clock", "#60A5FA", 16)}Beban pengerjaan</h4>
  <div class="mini-row"><span>Total estimasi</span><b>{stats["total_hours"]:.1f} jam</b></div>
  <div class="mini-row"><span>Masih tersisa</span><b>{remaining_hours:.1f} jam</b></div>
</div>
<div class="panel">
  <h4>{svg_icon("pin", "#E4E4E7", 16)}Status tugas</h4>
  <div class="mini-row"><span class="mini-label">{svg_icon("hourglass", "#A1A1AA", 14)}Belum mulai</span><b>{stats["pending"]}</b></div>
  <div class="mini-row"><span class="mini-label">{svg_icon("loader", "#60A5FA", 14)}Dikerjakan</span><b>{stats["in_progress"]}</b></div>
  <div class="mini-row"><span class="mini-label">{svg_icon("check_circle", "#4ADE80", 14)}Selesai</span><b>{stats["completed"]}</b></div>
</div>""")


def add_task():
    subhead("Tambah aktivitas baru", "Catat tugas kuliah atau kegiatan organisasi supaya tidak ada yang terlewat.")
    existing = sorted({t.course for t in st.session_state.tasks})
    form_col, tip_col = st.columns([2, 1], gap="large")

    with form_col:
        n = st.session_state.form_id  # key baru = form kosong kembali
        with st.form(f"add_task_form_{n}"):
            title = st.text_input("Nama tugas *", placeholder="Contoh: Makalah Etika Profesi", key=f"add_title_{n}")
            course = st.text_input("Mata kuliah / nama organisasi *", placeholder="Contoh: Dasar-Dasar Pemrograman", key=f"add_course_{n}")
            a, b = st.columns(2)
            category = a.radio("Kategori", CATEGORIES, horizontal=True, key=f"add_category_{n}")
            priority = b.selectbox("Prioritas", PRIORITIES, index=1, key=f"add_priority_{n}")
            c, d = st.columns(2)
            deadline = c.date_input("Deadline", value=hari_ini() + timedelta(days=3), key=f"add_deadline_{n}")
            hours = d.number_input("Estimasi pengerjaan (jam)", min_value=0.0, max_value=500.0, value=2.0, step=0.5, key=f"add_hours_{n}")
            submitted = st.form_submit_button("Simpan tugas", type="primary", icon=":material/save:", width="stretch")

        if submitted:
            try:
                task = build_validated_task(title, course, deadline, priority, hours, category)
                st.session_state.tasks.append(task)
                st.session_state.form_id += 1
                flash(f"Tugas '{task.title}' berhasil ditambahkan.")
            except ValueError as err:
                st.error(str(err), icon=":material/error:")

    with tip_col:
        render_html(f"""
<div class="panel">
  <h4>{svg_icon("lightbulb", "#FBBF24", 16)}Tips</h4>
  <div style="font-size:.86rem;line-height:1.7;color:#C4C4CE;">
- Beri nama tugas yang spesifik.<br>
- Prioritas <b style="color:#F4F4F5;">Tinggi</b> otomatis ditandai perlu perhatian.<br>
- Deadline ≤ 3 hari otomatis jadi <b style="color:#FBBF24;">Mendesak</b>.<br>
- Estimasi jam membantu melihat beban belajarmu.
  </div>
</div>""")
        if existing:
            render_html(f'<div class="panel"><h4>{svg_icon("book_open", "#E4E4E7", 16)}Sudah ada</h4><div>{"".join(badge(c, "#E4E4E7") for c in existing)}</div></div>')


def task_actions(task):
    tasks = st.session_state.tasks
    if task.status == "Belum mulai":
        c1, status_col, edit_col, del_col = st.columns(4)
        if c1.button("Mulai", key=f"start_{task.task_id}", icon=":material/play_arrow:", width="stretch"):
            task.mark_status("Dikerjakan")
            flash("Status diubah ke Dikerjakan.")
    else:
        status_col, edit_col, del_col = st.columns(3)

    if task.status != "Selesai":
        if status_col.button("Selesai", key=f"done_{task.task_id}", type="primary", icon=":material/check_circle:", width="stretch"):
            task.mark_status("Selesai")
            flash("Mantap, satu tugas selesai!")
    elif status_col.button("Buka lagi", key=f"reopen_{task.task_id}", icon=":material/undo:", width="stretch"):
        task.mark_status("Dikerjakan")
        flash("Tugas dibuka kembali.")

    with edit_col.popover("Edit", icon=":material/edit:", width="stretch"):
        with st.form(f"edit_form_{task.task_id}"):
            e_title = st.text_input("Nama tugas", value=task.title)
            e_course = st.text_input("Mata kuliah / organisasi", value=task.course)
            e_deadline = st.date_input("Deadline", value=task.deadline)
            e_cat = st.selectbox("Kategori", CATEGORIES, index=0 if task.category_name() == "Akademik" else 1)
            e_prio = st.selectbox("Prioritas", PRIORITIES, index=PRIORITIES.index(task.priority))
            e_hours = st.number_input("Estimasi (jam)", min_value=0.0, max_value=500.0, value=float(task.estimated_hours), step=0.5)
            e_status = st.selectbox("Status", STATUS_LIST, index=STATUS_LIST.index(task.status))
            save = st.form_submit_button("Simpan perubahan", type="primary", width="stretch")
        if save:
            try:
                tasks[tasks.index(task)] = build_validated_task(e_title, e_course, e_deadline, e_prio, e_hours, e_cat, task.task_id, e_status)
                flash("Perubahan tugas berhasil disimpan.")
            except ValueError as err:
                st.error(str(err), icon=":material/error:")

    with del_col.popover("Hapus", icon=":material/delete:", width="stretch"):
        st.write(f"Hapus **{task.title}**?")
        if st.button("Ya, hapus", key=f"del_{task.task_id}", type="primary", width="stretch"):
            st.session_state.tasks = [t for t in tasks if t.task_id != task.task_id]
            flash("Tugas berhasil dihapus.")


def manage_tasks():
    tasks = st.session_state.tasks
    subhead("Daftar & kelola tugas", "Cari, filter, ubah status, edit, atau hapus tugas dengan cepat.")
    if not tasks:
        empty_state("Tambahkan tugas lewat menu Tambah Tugas.")
        return

    f1, f2, f3 = st.columns([2, 2, 2])
    keyword = f1.text_input("Cari", placeholder="Judul tugas atau mata kuliah", icon=":material/search:")
    status_filter = f2.selectbox("Status", ["Semua"] + STATUS_LIST)
    category_filter = f3.selectbox("Kategori", ["Semua"] + CATEGORIES)
    filtered = filter_tasks(tasks, keyword, status_filter, category_filter)

    top_a, top_b = st.columns([3, 1])
    top_a.caption(f"Menampilkan **{len(filtered)}** dari {len(tasks)} tugas")
    table_view = top_b.toggle("Tampilan tabel")

    if not filtered:
        st.info("Tidak ada tugas yang cocok dengan pencarian/filter.", icon=":material/info:")
    elif table_view:
        st.dataframe(tasks_to_dataframe(filtered), hide_index=True, width="stretch")
    else:
        for task in filtered:
            with make_container(border=True, key=f"card_{task.task_id}"):
                render_task_card(task)
                task_actions(task)


def analysis():
    subhead("Analisis aktivitas", "Ringkasan progres dan beban kerja per mata kuliah/organisasi.")
    tasks = st.session_state.tasks
    stats = calculate_statistics(tasks)

    if stats["total"] == 0:
        empty_state("Tambahkan beberapa tugas dulu untuk melihat analisis.")
        return

    # 1. Ringkasan angka pakai st.metric biasa
    tugas_aktif = [t for t in tasks if t.status != "Selesai"]
    sisa_jam = sum(t.estimated_hours for t in tugas_aktif)

    c1, c2, c3 = st.columns(3)
    c1.metric("Tingkat selesai", f"{stats['completion_rate']:.0f}%")
    c2.metric("Sisa beban waktu", f"{sisa_jam:.1f} jam")
    c3.metric("Tugas terlambat", stats["overdue"])

    st.divider()

    # 2. Dua grafik sederhana berdampingan
    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("Rekap status")
        status_df = pd.DataFrame(
            {"Jumlah": [stats["pending"], stats["in_progress"], stats["completed"], stats["overdue"]]},
            index=STATUS_LIST + ["Terlambat"],
        )
        st.bar_chart(status_df, color="#60A5FA")
        st.caption("Catatan: tugas terlambat juga masuk hitungan Belum mulai / Dikerjakan.")

    with col_b:
        st.subheader("Sisa jam per matkul / organisasi")
        hours_left = {}
        for t in tugas_aktif:
            hours_left[t.course] = hours_left.get(t.course, 0.0) + t.estimated_hours

        if hours_left:
            st.bar_chart(pd.DataFrame({"Jam": hours_left}), color="#A78BFA")
        else:
            st.success("Semua tugas sudah selesai.")

    st.divider()

    # 3. Tabel rekap biasa
    st.subheader("Rekap per mata kuliah / organisasi")
    rows = []
    for course, d in stats["course_summary"].items():
        progres = round(d["selesai"] / d["total"] * 100, 1) if d["total"] else 0
        rows.append({
            "Mata kuliah / organisasi": course,
            "Total tugas": d["total"],
            "Selesai": d["selesai"],
            "Progres (%)": progres,
            "Estimasi jam": round(d["jam"], 1),
        })

    st.dataframe(
        pd.DataFrame(rows),
        hide_index=True,
        width="stretch",
        column_config={
            "Progres (%)": st.column_config.ProgressColumn(
                "Progres", min_value=0, max_value=100, format="%.0f%%"
            )
        },
    )

    # 4. Saran singkat
    st.subheader("Saran pengelolaan waktu")
    if stats["overdue"] > 0:
        st.warning(f"Ada {stats['overdue']} tugas terlambat. Kerjakan atau evaluasi terlebih dahulu.")
    elif stats["completion_rate"] >= 75:
        st.success("Progres sudah bagus, pertahankan.")
    else:
        st.info("Selesaikan tugas dengan deadline paling dekat terlebih dahulu.")


PAGES = {"Dashboard": dashboard, "Tambah Tugas": add_task, "Daftar & Kelola": manage_tasks, "Analisis": analysis}
# Menu atas, hanya tampil di layar HP (lihat MOBILE_CSS)
with st.container(key="cf_mobile_nav"):
    for nav_label, nav_key, _, _ in NAV_CONFIG:
        st.button(
            nav_label,
            key=f"mob_{nav_key}",
            type="primary" if page == nav_label else "secondary",
            width="stretch",
            on_click=navigate_to,
            args=(nav_label,),
        )
PAGES[page]()
render_html('<div class="cf-footer"><span><strong>CampusFlow</strong> • </span><span>Kelompok 20</span></div>')
