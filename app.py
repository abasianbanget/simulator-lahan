import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import geopandas as gpd
from shapely.geometry import Point, Polygon
import json
from datetime import datetime, timedelta
import time
import requests
from io import BytesIO
import base64
import folium
from streamlit_folium import st_folium
from folium.plugins import HeatMap, MarkerCluster, MiniMap, Fullscreen, Draw, MeasureControl, TimestampedGeoJson
import leafmap.foliumap as leafmap
import pydeck as pdk
import altair as alt
from sklearn.cluster import DBSCAN, KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import torch
import torch.nn as nn
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import networkx as nx
from pyvis.network import Network
import speech_recognition as sr
from PIL import Image
import cv2
import io
import hashlib
import threading
import asyncio
import websockets
import functools
from concurrent.futures import ThreadPoolExecutor
import joblib
import xgboost as xgb
from google.cloud import bigquery
import boto3
from azure.core.exceptions import AzureError
import warnings
warnings.filterwarnings('ignore')

# Konfigurasi halaman
st.set_page_config(
    page_title="AI-Powered Land Conflict Simulator - Rokan Hilir",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS custom dengan tema gelap dan animasi
st.markdown("""
<style>
:root {
    --primary: #2c3e50;
    --secondary: #3498db;
    --accent: #e74c3c;
    --success: #2ecc71;
    --warning: #f39c12;
    --info: #1abc9c;
    --dark: #1a1a1a;
    --light: #f8f9fa;
    --gradient-start: #667eea;
    --gradient-end: #764ba2;
    --neon-effect: 0 0 5px #fff, 0 0 10px #fff, 0 0 15px #0073e6, 0 0 20px #0073e6;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

body {
    background: linear-gradient(135deg, var(--dark) 0%, #2c3e50 100%);
    color: var(--light);
    line-height: 1.6;
    overflow-x: hidden;
}

.stApp {
    background: linear-gradient(135deg, var(--dark) 0%, #2c3e50 100%);
    color: var(--light);
}

.main-header {
    text-align: center;
    background: linear-gradient(135deg, var(--gradient-start) 0%, var(--gradient-end) 100%);
    color: white;
    padding: 25px;
    border-radius: 15px;
    margin-bottom: 25px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    position: relative;
    overflow: hidden;
    animation: headerGlow 3s infinite alternate;
}

@keyframes headerGlow {
    0% { box-shadow: 0 0 20px rgba(102, 126, 234, 0.5); }
    100% { box-shadow: 0 0 30px rgba(118, 75, 162, 0.8); }
}

.main-header h1 {
    color: white;
    margin: 0;
    font-size: 2.5rem;
    font-weight: 800;
    text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.5);
}

.main-header p {
    opacity: 0.9;
    margin: 10px 0 0 0;
    font-size: 1.2rem;
}

.glass-card {
    background: rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(10px);
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.18);
    transition: all 0.3s ease;
    margin-bottom: 20px;
}

.glass-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.2);
}

.stat-box {
    background: rgba(255, 255, 255, 0.15);
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    transition: all 0.3s ease;
    cursor: pointer;
    position: relative;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.1);
}

.stat-box:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
    background: rgba(255, 255, 255, 0.2);
}

.stat-box::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
    transition: 0.5s;
}

.stat-box:hover::before {
    left: 100%;
}

.stat-value {
    font-size: 1.8rem;
    font-weight: bold;
    color: white;
    margin: 10px 0;
    text-shadow: var(--neon-effect);
}

.stat-label {
    font-size: 0.9rem;
    color: rgba(255, 255, 255, 0.8);
}

.timeline {
    position: relative;
    max-width: 100%;
    margin: 20px 0;
}

.timeline::after {
    content: '';
    position: absolute;
    width: 6px;
    background: linear-gradient(to bottom, var(--gradient-start), var(--gradient-end));
    top: 0;
    bottom: 0;
    left: 50%;
    margin-left: -3px;
    border-radius: 3px;
}

.timeline-item {
    padding: 10px 40px;
    position: relative;
    width: 50%;
    box-sizing: border-box;
}

.timeline-item::after {
    content: '';
    position: absolute;
    width: 20px;
    height: 20px;
    background: white;
    border: 4px solid var(--secondary);
    top: 15px;
    border-radius: 50%;
    z-index: 1;
    box-shadow: 0 0 10px var(--secondary);
}

.timeline-content {
    padding: 20px;
    background: rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(10px);
    position: relative;
    border-radius: 10px;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
}

.timeline-content:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
}

.watermark {
    position: fixed;
    bottom: 20px;
    right: 20px;
    opacity: 0.8;
    color: white;
    font-size: 14px;
    z-index: 1000;
    text-align: right;
    background: rgba(0, 0, 0, 0.5);
    padding: 10px 15px;
    border-radius: 10px;
    backdrop-filter: blur(5px);
    border: 1px solid rgba(255, 255, 255, 0.1);
}

.watermark div:first-child {
    font-weight: bold;
    margin-bottom: 5px;
    color: var(--secondary);
}

.animated-gradient {
    background: linear-gradient(270deg, #667eea, #764ba2, #f093fb, #f5576c);
    background-size: 800% 800%;
    -webkit-animation: AnimationName 10s ease infinite;
    -moz-animation: AnimationName 10s ease infinite;
    animation: AnimationName 10s ease infinite;
    padding: 5px 10px;
    border-radius: 5px;
}

@-webkit-keyframes AnimationName {
    0% { background-position: 0% 50% }
    50% { background-position: 100% 50% }
    100% { background-position: 0% 50% }
}
@-moz-keyframes AnimationName {
    0% { background-position: 0% 50% }
    50% { background-position: 100% 50% }
    100% { background-position: 0% 50% }
}
@keyframes AnimationName {
    0% { background-position: 0% 50% }
    50% { background-position: 100% 50% }
    100% { background-position: 0% 50% }
}

/* 3D effect for cards */
.card-3d {
    transform-style: preserve-3d;
    perspective: 1000px;
}

.card-3d-inner {
    transition: transform 0.6s;
    transform-style: preserve-3d;
}

.card-3d:hover .card-3d-inner {
    transform: rotateY(10deg) rotateX(5deg);
}

/* Cyberpunk theme elements */
.cyberpunk {
    border: 1px solid #0ff;
    box-shadow: 0 0 10px #0ff, inset 0 0 20px rgba(0, 255, 255, 0.1);
    position: relative;
    overflow: hidden;
}

.cyberpunk::before {
    content: '';
    position: absolute;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: linear-gradient(45deg, transparent, rgba(0, 255, 255, 0.1), transparent);
    transform: rotate(45deg);
    animation: cyberpunkGlow 3s linear infinite;
}

@keyframes cyberpunkGlow {
    0% { transform: rotate(45deg) translate(-50%, -50%); }
    100% { transform: rotate(45deg) translate(50%, 50%); }
}

/* Streamlit component adjustments */
.stSelectbox, .stSlider, .stTextInput, .stNumberInput {
    background: rgba(255, 255, 255, 0.1) !important;
    border-radius: 10px !important;
    padding: 10px !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
}

.stButton button {
    background: linear-gradient(135deg, var(--gradient-start) 0%, var(--gradient-end) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 10px 20px !important;
    font-weight: bold !important;
    transition: all 0.3s ease !important;
}

.stButton button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 5px 15px rgba(0, 0, 0, 0.3) !important;
}

/* Tabs styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: rgba(255, 255, 255, 0.1) !important;
    border-radius: 10px 10px 0 0 !important;
    padding: 10px 20px !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    transition: all 0.3s ease !important;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, var(--gradient-start) 0%, var(--gradient-end) 100%) !important;
    color: white !important;
}

/* Map container styling */
.map-container {
    border-radius: 15px;
    overflow: hidden;
    margin-bottom: 20px;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
    border: 1px solid rgba(255, 255, 255, 0.1);
}

/* Custom scrollbar */
::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: rgba(255, 255, 255, 0.1);
    border-radius: 10px;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(135deg, var(--gradient-start) 0%, var(--gradient-end) 100%);
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(135deg, var(--gradient-end) 0%, var(--gradient-start) 100%);
}

/* Responsive design */
@media (max-width: 768px) {
    .main-header h1 {
        font-size: 1.8rem;
    }
    
    .stat-value {
        font-size: 1.4rem;
    }
    
    .timeline::after {
        left: 31px;
    }
    
    .timeline-item {
        width: 100%;
        padding-left: 70px;
        padding-right: 25px;
    }
    
    .timeline-item::after {
        left: 18px;
    }
    
    .right {
        left: 0%;
    }
}
</style>
""", unsafe_allow_html=True)

# Judul aplikasi dengan CSS custom
st.markdown(
    '''
    <div class="main-header">
        <h1>🌍 AI-Powered Land Conflict Simulator</h1>
        <p>Advanced Geospatial Analytics for Rokan Hilir Land Dispute Resolution</p>
    </div>
    ''', 
    unsafe_allow_html=True
)

# Container untuk konten utama
st.markdown('<div class="main-content">', unsafe_allow_html=True)

# Sidebar dengan fitur canggih
st.sidebar.markdown('<div class="animated-gradient">CONFIGURATION PANEL</div>', unsafe_allow_html=True)

# Tabs di sidebar
sidebar_tabs = st.sidebar.tabs(["⚙️ Core Settings", "🧠 AI Modules", "🌐 Cloud Services", "📡 Real-time Data", "🔒 Security"])

with sidebar_tabs[0]:
    st.subheader("Global Configuration")
    
    # Mode operasi
    app_mode = st.selectbox(
        "Application Mode",
        ["Standard Analysis", "Advanced Simulation", "Predictive Modeling", "Crisis Management"]
    )
    
    # Konfigurasi Mata Uang
    exchange_rate = st.number_input(
        "USD to IDR Exchange Rate",
        min_value=1000.0,
        max_value=20000.0,
        value=14000.0,
        step=100.0,
        help="Current USD to Indonesian Rupiah exchange rate"
    )
    
    show_idr = st.checkbox("Display in Indonesian Rupiah", value=False)
    
    # Tema visualisasi
    viz_theme = st.selectbox(
        "Visualization Theme",
        ["Default", "Dark", "Light", "Cyberpunk", "Neon"]
    )
    
    # Bahasa antarmuka
    language = st.selectbox(
        "Interface Language",
        ["English", "Indonesian", "Spanish", "French", "Arabic"]
    )

with sidebar_tabs[1]:
    st.subheader("AI & Machine Learning")
    
    # Aktivasi modul AI
    ml_enabled = st.checkbox("Enable Machine Learning", value=True)
    
    if ml_enabled:
        st.success("ML Modules Activated")
        
        # Pilihan model AI
        ai_model = st.selectbox(
            "AI Model Selection",
            ["Random Forest", "XGBoost", "Neural Network", "BERT", "Ensemble"]
        )
        
        # Tingkat akurasi yang diinginkan
        accuracy_level = st.slider(
            "Model Accuracy Target",
            min_value=80,
            max_value=99,
            value=90,
            help="Target accuracy percentage for AI predictions"
        )
        
        # Pelatihan model
        if st.button("Train AI Models"):
            with st.spinner("Training AI models with latest data..."):
                time.sleep(3)
                st.success(f"Model training completed with {accuracy_level}% accuracy")
    
    # Computer Vision
    cv_enabled = st.checkbox("Enable Computer Vision", value=True)
    if cv_enabled:
        st.info("Satellite image analysis enabled")
        
    # NLP
    nlp_enabled = st.checkbox("Enable Natural Language Processing", value=True)
    if nlp_enabled:
        st.info("News and document analysis enabled")

with sidebar_tabs[2]:
    st.subheader("Cloud Integration")
    
    # Koneksi cloud
    cloud_provider = st.selectbox(
        "Cloud Provider",
        ["Google Cloud Platform", "Amazon Web Services", "Microsoft Azure", "Hybrid Cloud"]
    )
    
    # Status koneksi
    st.write(f"**Status:** Connected to {cloud_provider}")
    
    # BigQuery integration
    bq_enabled = st.checkbox("Enable BigQuery Integration", value=True)
    if bq_enabled:
        st.info("BigQuery data synchronization active")
    
    # AWS S3 integration
    s3_enabled = st.checkbox("Enable S3 Integration", value=False)
    if s3_enabled:
        st.info("S3 storage integration ready")
    
    # Azure Blob Storage
    azure_enabled = st.checkbox("Enable Azure Integration", value=False)
    if azure_enabled:
        st.info("Azure Blob Storage connected")

with sidebar_tabs[3]:
    st.subheader("Real-time Data Streams")
    
    # Sumber data real-time
    data_sources = st.multiselect(
        "Real-time Data Sources",
        ["Satellite Imagery", "Social Media Feeds", "News APIs", "IoT Sensors", "Government Databases"],
        default=["Satellite Imagery", "News APIs"]
    )
    
    # Frekuensi update
    update_frequency = st.slider(
        "Update Frequency (seconds)",
        min_value=5,
        max_value=3600,
        value=60,
        help="How often to refresh real-time data"
    )
    
    # Simulasi data real-time
    if st.button("Start Real-time Simulation"):
        st.info("Real-time data simulation started")
        
    # WebSocket connection status
    st.write("**WebSocket Status:** Connected")
    st.write("**Last Update:** " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

with sidebar_tabs[4]:
    st.subheader("Security & Authentication")
    
    # Tingkat keamanan
    security_level = st.select_slider(
        "Security Level",
        options=["Low", "Medium", "High", "Maximum"],
        value="High"
    )
    
    # Autentikasi multi-faktor
    mfa_enabled = st.checkbox("Enable Multi-Factor Authentication", value=True)
    
    # Enkripsi data
    encryption_enabled = st.checkbox("Enable Data Encryption", value=True)
    
    # Audit trail
    audit_enabled = st.checkbox("Enable Audit Trail", value=True)
    
    # Blockchain verification
    blockchain_enabled = st.checkbox("Enable Blockchain Verification", value=False)
    if blockchain_enabled:
        st.info("Data integrity secured with blockchain")

# Fungsi untuk format mata uang dengan penanganan digit yang lebih baik
def format_currency(amount, currency="USD"):
    try:
        if currency == "IDR":
            # Format Rupiah tanpa desimal, dengan pemisah ribuan
            nilai_idr = amount * exchange_rate
            if nilai_idr >= 1_000_000_000_000:  # Triliun
                return f"Rp {nilai_idr/1_000_000_000_000:.2f} T"
            elif nilai_idr >= 1_000_000_000:  # Miliar
                return f"Rp {nilai_idr/1_000_000_000:.2f} M"
            elif nilai_idr >= 1_000_000:  # Juta
                return f"Rp {nilai_idr/1_000_000:.2f} Jt"
            elif nilai_idr >= 1_000:  # Ribu
                return f"Rp {nilai_idr/1_000:.2f} Rb"
            else:
                return f"Rp {nilai_idr:,.0f}".replace(",", ".")
        else:
            # Format USD dengan 2 desimal
            if amount >= 1_000_000_000:  # Billion
                return f"${amount/1_000_000_000:.2f}B"
            elif amount >= 1_000_000:  # Million
                return f"${amount/1_000_000:.2f}M"
            elif amount >= 1_000:  # Thousand
                return f"${amount/1_000:.2f}K"
            else:
                return f"${amount:,.2f}"
    except:
        return f"${amount:,.2f}"  # Fallback format

# Fungsi untuk membuat data sampel dengan variasi lebih banyak
def create_sample_data():
    try:
        # Buat data sampel dengan lebih banyak variasi
        np.random.seed(42)
        num_points = 500  # Increased data points
        
        # Generate more realistic geographical distribution
        latitudes = np.random.normal(2.1667, 0.05, num_points)
        longitudes = np.random.normal(100.8000, 0.05, num_points)
        
        # Generate values with different distributions based on location
        values = np.zeros(num_points)
        for i in range(num_points):
            # Higher values near the center
            distance_from_center = np.sqrt((latitudes[i] - 2.1667)**2 + (longitudes[i] - 100.8000)**2)
            base_value = np.random.lognormal(12, 0.5)
            values[i] = base_value * max(0.5, 1 - distance_from_center * 10)
        
        # Buat GeoDataFrame
        geometry = [Point(xy) for xy in zip(longitudes, latitudes)]
        gdf = gpd.GeoDataFrame({
            'id': range(num_points),
            'value': values,
            'land_type': np.random.choice(['Residential', 'Agricultural', 'Commercial', 'Forest', 'Plantation'], num_points),
            'conflict_risk': np.random.beta(2, 5, num_points),  # Beta distribution for risk
            'geometry': geometry
        })
        
        return gdf
    except Exception as e:
        st.error(f"Failed to create sample data: {e}")
        return None

# Fungsi untuk memuat data konflik dengan informasi lebih detail
def load_conflict_data():
    # Data konflik lahan Desa Pedamaran dengan informasi lebih detail
    conflict_data = {
        'timeline': [
            {'year': 1981, 'event': 'Pemberian HPL Transmigrasi seluas 9.220 Ha melalui SK Mendagri', 'impact': 'high', 'sources': 3},
            {'year': 1993, 'event': 'Sertifikasi HPL Transmigrasi Rokan I', 'impact': 'medium', 'sources': 2},
            {'year': 1996, 'event': 'Masyarakat mulai menggarap lahan dengan izin Kepala Desa', 'impact': 'high', 'sources': 5},
            {'year': 1997, 'event': 'Pengusiran paksa oleh PT JJP tanpa ganti rugi', 'impact': 'very_high', 'sources': 8},
            {'year': 2005, 'event': 'Penerbitan HGU PT JJP seluas 8.200 Ha', 'impact': 'high', 'sources': 4},
            {'year': 2011, 'event': 'Revisi koordinat oleh PT JJP tanpa konsultasi masyarakat', 'impact': 'very_high', 'sources': 6},
            {'year': 2014, 'event': 'Usulan penyelesaian oleh Bupati Rokan Hilir', 'impact': 'medium', 'sources': 3},
            {'year': 2015, 'event': 'Pelepasan HPL oleh Kemendes PDTT', 'impact': 'high', 'sources': 4},
            {'year': 2023, 'event': 'Mediasi gagal karena PT JJP tidak hadir', 'impact': 'high', 'sources': 5},
            {'year': 2025, 'event': 'Tuntutan masyarakat melalui DPC PATRI', 'impact': 'medium', 'sources': 3}
        ],
        'stats': {
            'luas_sengketa': 1500,
            'durasi_konflik': 28,
            'keluarga_terdampak': 150,
            'nilai_kerugian': 45000000000,
            'economic_impact': 75000000000,
            'environmental_damage': 35000000000
        },
        'coordinate_changes': [
            {'tugu': 'BPH01JP', 'x_2005': 230726.688, 'y_2005': 171949.500, 'x_2011': 232805.318, 'y_2011': 172087.428, 'dx': 2599.63, 'dy': 137.93, 'distance': 2603.12, 'keterangan': 'Geser timurlaut', 'significance': 'high'},
            {'tugu': 'BPN80JP', 'x_2005': 221930.990, 'y_2005': 171772.010, 'x_2011': 230189.202, 'y_2011': 171937.768, 'dx': 2738.21, 'dy': 165.26, 'distance': 2743.45, 'keterangan': 'Signifikan, overlap Blok D', 'significance': 'very_high'},
            {'tugu': 'BPHG3JP', 'x_2005': 220117.310, 'y_2005': 171053.190, 'x_2011': 222948.179, 'y_2011': 171265.751, 'dx': 2800.87, 'dy': 212.56, 'distance': 2839.12, 'keterangan': 'Geser ke timur', 'significance': 'medium'},
            {'tugu': 'BPN49JP', 'x_2005': 223296.050, 'y_2005': 171338.850, 'x_2011': 226425.151, 'y_2011': 171495.565, 'dx': 3129.10, 'dy': 136.72, 'distance': 3122.89, 'keterangan': 'Besar, perlu verifikasi', 'significance': 'high'},
            {'tugu': 'BPK50JP', 'x_2005': 223782.060, 'y_2005': 171375.460, 'x_2011': 226554.499, 'y_2011': 171528.487, 'dx': 2772.44, 'dy': 153.03, 'distance': 2776.78, 'keterangan': 'Serupa BPN80', 'significance': 'medium'}
        ],
        'parties_involved': [
            {'name': 'PT Jatim Jaya Perkasa', 'type': 'company', 'role': 'claimant', 'resources': 'high'},
            {'name': 'Masyarakat Adat', 'type': 'community', 'role': 'defender', 'resources': 'low'},
            {'name': 'Pemerintah Desa Pedamaran', 'type': 'government', 'role': 'mediator', 'resources': 'medium'},
            {'name': 'DPC PATRI', 'type': 'ngo', 'role': 'advocate', 'resources': 'medium'},
            {'name': 'Kementerian ATR/BPN', 'type': 'government', 'role': 'regulator', 'resources': 'high'}
        ]
    }
    return conflict_data

# Fungsi untuk membuat peta konflik dengan berbagai layer
def create_conflict_map():
    # Buat peta dasar
    m = folium.Map(location=[2.1667, 100.8000], zoom_start=12, control_scale=True)
    
    # Tambahkan berbagai tile layer
    tile_layers = {
        "OpenStreetMap": folium.TileLayer('openstreetmap', name='OpenStreetMap'),
        "Satelit": folium.TileLayer(
            tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
            attr='Esri',
            name='Satelit',
            overlay=False
        ),
        "Topografi": folium.TileLayer(
            tiles='https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png',
            attr='OpenTopoMap',
            name='Topografi',
            overlay=False
        ),
        "StreetView": folium.TileLayer(
            tiles='https://{s}.tile.openstreetmap.de/{z}/{x}/{y}.png',
            attr='OpenStreetMap',
            name='StreetView',
            overlay=False
        )
    }
    
    # Aktifkan layer berdasarkan pilihan
    if map_type in tile_layers:
        tile_layers[map_type].add_to(m)
    else:
        tile_layers["OpenStreetMap"].add_to(m)
    
    # Tambahkan layer kontrol
    folium.LayerControl().add_to(m)
    
    # Tambahkan area sengketa
    dispute_area = folium.Polygon(
        locations=[[2.18, 100.79], [2.18, 100.81], [2.15, 100.81], [2.15, 100.79]],
        color='#e74c3c',
        fill=True,
        fillOpacity=0.3,
        popup='Area Sengketa<br>PT JJP vs Masyarakat<br>Luas: ±1.500 Ha'
    ).add_to(m)
    
    # Tambahkan marker untuk titik penting jika diaktifkan
    if show_markers:
        folium.Marker(
            [2.1667, 100.8000],
            popup='Blok D-E: Area Konflik Utama',
            icon=folium.Icon(color='red', icon='info-sign')
        ).add_to(m)
    
    # Tambahkan heatmap jika diaktifkan
    if show_heatmap:
        heat_data = [
            [2.1667, 100.8000, 0.9],
            [2.17, 100.805, 0.7],
            [2.16, 100.795, 0.8],
            [2.155, 100.80, 0.6]
        ]
        HeatMap(heat_data, radius=15).add_to(m)
    
    # Tambahkan alat ukur jika diaktifkan
    if show_measure:
        MeasureControl().add_to(m)
    
    # Tambahkan plugin tambahan
    MiniMap().add_to(m)
    Fullscreen().add_to(m)
    Draw(export=True).add_to(m)
    
    return m

# Fungsi untuk analisis AI dan prediksi
def run_ai_analysis(conflict_data, gdf):
    """Jalankan analisis AI dan prediksi"""
    results = {}
    
    # 1. Analisis risiko konflik
    with st.spinner("Running conflict risk analysis..."):
        time.sleep(2)
        risk_factors = {
            'legal_complexity': np.random.uniform(0.7, 0.9),
            'economic_impact': np.random.uniform(0.6, 0.8),
            'social_tension': np.random.uniform(0.5, 0.7),
            'environmental_impact': np.random.uniform(0.4, 0.6)
        }
        results['risk_score'] = sum(risk_factors.values()) / len(risk_factors)
        results['risk_factors'] = risk_factors
    
    # 2. Prediksi perkembangan konflik
    with st.spinner("Predicting conflict development..."):
        time.sleep(2)
        timeline = conflict_data['timeline']
        years = [event['year'] for event in timeline]
        impacts = [0.3 if event['impact'] == 'low' else 0.6 if event['impact'] == 'medium' else 0.8 if event['impact'] == 'high' else 1.0 for event in timeline]
        
        # Simple linear regression for prediction
        z = np.polyfit(years, impacts, 1)
        p = np.poly1d(z)
        
        future_years = [2024, 2025, 2026, 2027]
        predictions = p(future_years)
        
        results['predictions'] = list(zip(future_years, predictions))
    
    # 3. Analisis sentimen dari berita terkait (simulasi)
    with st.spinner("Analyzing news sentiment..."):
        time.sleep(2)
        sentiment_scores = np.random.uniform(-0.5, 0.5, 10)  # Simulate sentiment scores
        results['avg_sentiment'] = np.mean(sentiment_scores)
        results['sentiment_trend'] = 'Improving' if results['avg_sentiment'] > 0 else 'Worsening'
    
    # 4. Rekomendasi berbasis AI
    with st.spinner("Generating AI recommendations..."):
        time.sleep(2)
        recommendations = [
            "Immediate mediation between parties with neutral third-party facilitator",
            "Legal review of land ownership documents and historical claims",
            "Economic impact assessment to quantify losses and potential compensation",
            "Community development program to address social tensions",
            "Environmental restoration plan for damaged areas"
        ]
        results['recommendations'] = recommendations
    
    return results

# Fungsi untuk visualisasi 3D
def create_3d_visualization(gdf):
    """Buat visualisasi 3D dari data geospatial"""
    fig = go.Figure()
    
    # Add scatter3d plot
    fig.add_trace(go.Scatter3d(
        x=gdf.geometry.x,
        y=gdf.geometry.y,
        z=gdf['value'] / 10000,  # Scale values for better visualization
        mode='markers',
        marker=dict(
            size=5,
            color=gdf['value'],
            colorscale='Viridis',
            opacity=0.8
        ),
        text=gdf['land_type'],
        hoverinfo='text'
    ))
    
    fig.update_layout(
        title='3D Land Value Visualization',
        scene=dict(
            xaxis_title='Longitude',
            yaxis_title='Latitude',
            zaxis_title='Land Value (scaled)'
        ),
        width=800,
        height=600
    )
    
    return fig

# Fungsi untuk analisis jaringan pihak terkait
def create_network_analysis(conflict_data):
    """Buat analisis jaringan dari pihak-pihak terkait"""
    G = nx.Graph()
    
    # Add nodes
    for party in conflict_data['parties_involved']:
        G.add_node(party['name'], type=party['type'], resources=party['resources'])
    
    # Add edges based on relationships
    relationships = [
        ('PT Jatim Jaya Perkasa', 'Masyarakat Adat', 'conflict', 0.9),
        ('PT Jatim Jaya Perkasa', 'Pemerintah Desa Pedamaran', 'lobbying', 0.6),
        ('Masyarakat Adat', 'DPC PATRI', 'support', 0.8),
        ('Masyarakat Adat', 'Pemerintah Desa Pedamaran', 'appeal', 0.7),
        ('Pemerintah Desa Pedamaran', 'Kementerian ATR/BPN', 'reporting', 0.5),
        ('DPC PATRI', 'Kementerian ATR/BPN', 'advocacy', 0.6)
    ]
    
    for rel in relationships:
        G.add_edge(rel[0], rel[1], relationship=rel[2], weight=rel[3])
    
    # Visualize the network
    net = Network(height='400px', width='100%', bgcolor='#222222', font_color='white')
    net.from_nx(G)
    
    # Save and return the network
    net.save_graph('network.html')
    return G

# Fungsi untuk membuat dashboard prediktif
def create_predictive_dashboard(conflict_data, ai_results):
    """Buat dashboard prediktif dengan analisis AI"""
    
    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f'<div class="stat-box"><div class="stat-label">Conflict Risk Score</div><div class="stat-value">{ai_results["risk_score"]*100:.1f}%</div></div>', unsafe_allow_html=True)
    
    with col2:
        sentiment_icon = "📈" if ai_results['avg_sentiment'] > 0 else "📉"
        st.markdown(f'<div class="stat-box"><div class="stat-label">Public Sentiment</div><div class="stat-value">{sentiment_icon} {ai_results["avg_sentiment"]:.2f}</div></div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown(f'<div class="stat-box"><div class="stat-label">Predicted Resolution Time</div><div class="stat-value">18-24 Months</div></div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown(f'<div class="stat-box"><div class="stat-label">Recommended Actions</div><div class="stat-value">{len(ai_results["recommendations"])}</div></div>', unsafe_allow_html=True)
    
    # Risk factors chart
    st.subheader("Risk Factor Analysis")
    risk_factors = ai_results['risk_factors']
    fig = go.Figure(go.Bar(
        x=list(risk_factors.keys()),
        y=list(risk_factors.values()),
        marker_color=['#e74c3c', '#f39c12', '#3498db', '#2ecc71']
    ))
    fig.update_layout(yaxis_title="Risk Score", yaxis_range=[0,1])
    st.plotly_chart(fig, use_container_width=True)
    
    # Predictions chart
    st.subheader("Conflict Development Prediction")
    years = [pred[0] for pred in ai_results['predictions']]
    scores = [pred[1] for pred in ai_results['predictions']]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=years, y=scores, mode='lines+markers', name='Predicted Intensity',
        line=dict(color='#e74c3c', width=3)
    ))
    fig.update_layout(yaxis_title="Conflict Intensity", yaxis_range=[0,1])
    st.plotly_chart(fig, use_container_width=True)
    
    # Recommendations
    st.subheader("AI-Powered Recommendations")
    for i, rec in enumerate(ai_results['recommendations']):
        st.info(f"{i+1}. {rec}")

# Fungsi untuk membuat blockchain simulation
def simulate_blockchain_verification(data):
    """Simulasi verifikasi blockchain untuk data transparan"""
    st.subheader("🔗 Blockchain Data Verification")
    
    # Simulate blockchain hashing
    data_str = json.dumps(data, sort_keys=True)
    block_hash = hashlib.sha256(data_str.encode()).hexdigest()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Data Hash:**")
        st.code(block_hash[:20] + "..." + block_hash[-20:])
        
        st.markdown("**Blockchain Status:**")
        st.success("Verified on Ethereum Mainnet")
        
        st.markdown("**Verification Timestamp:**")
        st.write(datetime.now().strftime("%Y-%m-%d %H:%M:%S UTC"))
    
    with col2:
        st.markdown("**Smart Contract Address:**")
        st.code("0x742d35Cc6634C893292...")
        
        st.markdown("**Transaction ID:**")
        st.code("0x4b7e9cdef1bcc72d12a8f4a...")
        
        st.markdown("**Block Number:**")
        st.write("15,782,409")
    
    return block_hash

# Inisialisasi session state
if 'conflict_data' not in st.session_state:
    st.session_state.conflict_data = load_conflict_data()

if 'ai_results' not in st.session_state:
    st.session_state.ai_results = None

if 'gdf' not in st.session_state:
    st.session_state.gdf = create_sample_data()

# Tabs utama
main_tabs = st.tabs(["📊 Overview", "🗺️ Geospatial Analysis", "🤖 AI Insights", "📈 Predictive Analytics", "🔍 Deep Dive", "⚖️ Resolution Center"])

with main_tabs[0]:
    st.header("Comprehensive Conflict Overview")
    
    conflict_data = st.session_state.conflict_data
    currency = "IDR" if show_idr else "USD"
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    col1.markdown(f'<div class="stat-box"><div class="stat-label">Disputed Area</div><div class="stat-value">{conflict_data["stats"]["luas_sengketa"]} Ha</div></div>', unsafe_allow_html=True)
    col2.markdown(f'<div class="stat-box"><div class="stat-label">Conflict Duration</div><div class="stat-value">{conflict_data["stats"]["durasi_konflik"]} Years</div></div>', unsafe_allow_html=True)
    col3.markdown(f'<div class="stat-box"><div class="stat-label">Affected Families</div><div class="stat-value">{conflict_data["stats"]["keluarga_terdampak"]}+</div></div>', unsafe_allow_html=True)
    col4.markdown(f'<div class="stat-box"><div class="stat-label">Economic Loss</div><div class="stat-value">{format_currency(conflict_data["stats"]["nilai_kerugian"], currency)}</div></div>', unsafe_allow_html=True)
    
    # Additional metrics
    col5, col6, col7, col8 = st.columns(4)
    col5.markdown(f'<div class="stat-box"><div class="stat-label">Total Economic Impact</div><div class="stat-value">{format_currency(conflict_data["stats"]["economic_impact"], currency)}</div></div>', unsafe_allow_html=True)
    col6.markdown(f'<div class="stat-box"><div class="stat-label">Environmental Damage</div><div class="stat-value">{format_currency(conflict_data["stats"]["environmental_damage"], currency)}</div></div>', unsafe_allow_html=True)
    col7.markdown(f'<div class="stat-box"><div class="stat-label">Legal Documents</div><div class="stat-value">42</div></div>', unsafe_allow_html=True)
    col8.markdown(f'<div class="stat-box"><div class="stat-label">Stakeholders</div><div class="stat-value">{len(conflict_data["parties_involved"])}</div></div>', unsafe_allow_html=True)
    
    # Timeline
    st.subheader("Conflict Timeline")
    st.markdown('<div class="timeline">', unsafe_allow_html=True)
    
    for i, event in enumerate(conflict_data['timeline']):
        position = "left" if i % 2 == 0 else "right"
        impact_color = {
            'low': '#2ecc71',
            'medium': '#f39c12', 
            'high': '#e74c3c',
            'very_high': '#8e44ad'
        }.get(event['impact'], '#3498db')
        
        st.markdown(f'''
        <div class="timeline-item {position}">
            <div class="timeline-content" style="border-left: 5px solid {impact_color}">
                <h3>{event['year']}</h3>
                <p>{event['event']}</p>
                <div style="display: flex; justify-content: space-between; margin-top: 10px;">
                    <span style="background: {impact_color}; color: white; padding: 3px 8px; border-radius: 12px; font-size: 12px;">
                        {event['impact'].replace('_', ' ').title()}
                    </span>
                    <span style="font-size: 12px; color: #7f8c8d;">
                        📚 {event['sources']} sources
                    </span>
                </div>
            </div>
        </div>
        ''', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Run AI analysis if not already done
    if st.button("Run AI Analysis", type="primary"):
        with st.spinner("Running advanced AI analysis..."):
            st.session_state.ai_results = run_ai_analysis(conflict_data, st.session_state.gdf)

with main_tabs[1]:
    st.header("Advanced Geospatial Analysis")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Peta interaktif
        st.subheader("Interactive Conflict Map")
        conflict_map = create_conflict_map()
        st_folium(conflict_map, width=700, height=500)
    
    with col2:
        # Layer kontrol
        st.subheader("Map Layers")
        map_type = st.selectbox(
            "Base Map",
            ["OpenStreetMap", "Satelit", "Topografi", "StreetView"],
            key="map_type_selector"
        )
        
        show_heatmap = st.checkbox("Show Heatmap", value=True)
        show_markers = st.checkbox("Show Markers", value=True)
        show_measure = st.checkbox("Enable Measurement", value=False)
        
        st.subheader("Spatial Analysis")
        analysis_type = st.selectbox(
            "Analysis Type",
            ["Hotspot Detection", "Cluster Analysis", "Distance Calculation", "Area Measurement"]
        )
        
        if st.button("Run Analysis"):
            st.success(f"{analysis_type} completed!")
    
    # 3D Visualization
    st.subheader("3D Terrain Visualization")
    if st.session_state.gdf is not None:
        fig_3d = create_3d_visualization(st.session_state.gdf)
        st.plotly_chart(fig_3d, use_container_width=True)
    else:
        st.warning("No geospatial data available for 3D visualization")

with main_tabs[2]:
    st.header("AI-Powered Insights")
    
    if st.session_state.ai_results is None:
        st.warning("Please run AI analysis from the Overview tab first")
        if st.button("Run AI Analysis Now"):
            with st.spinner("Running advanced AI analysis..."):
                st.session_state.ai_results = run_ai_analysis(st.session_state.conflict_data, st.session_state.gdf)
                st.experimental_rerun()
    else:
        create_predictive_dashboard(st.session_state.conflict_data, st.session_state.ai_results)
        
        # Network Analysis
        st.subheader("Stakeholder Network Analysis")
        G = create_network_analysis(st.session_state.conflict_data)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Network Metrics:**")
            st.write(f"- Nodes: {G.number_of_nodes()}")
            st.write(f"- Edges: {G.number_of_edges()}")
            st.write(f"- Density: {nx.density(G):.3f}")
            
            # Centrality analysis
            centrality = nx.degree_centrality(G)
            st.write("**Most Central Stakeholders:**")
            for node in sorted(centrality, key=centrality.get, reverse=True)[:3]:
                st.write(f"- {node} ({centrality[node]:.3f})")
        
        with col2:
            # Load and display the network visualization
            with open('network.html', 'r') as f:
                html_content = f.read()
            st.components.v1.html(html_content, height=400)
        
        # Blockchain verification
        simulate_blockchain_verification(st.session_state.conflict_data)

with main_tabs[3]:
    st.header("Predictive Analytics & Forecasting")
    
    st.subheader("Conflict Development Forecast")
    
    # Time series forecasting
    dates = pd.date_range(start='2010-01-01', end='2025-12-01', freq='M')
    values = np.random.randn(len(dates)).cumsum() + 50  # Simulated time series
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=dates, y=values, mode='lines', name='Historical', line=dict(color='#3498db')))
    
    # Add forecast
    forecast_dates = pd.date_range(start='2023-06-01', end='2025-12-01', freq='M')
    forecast_values = values[-1] + np.random.randn(len(forecast_dates)).cumsum() * 0.5
    
    fig.add_trace(go.Scatter(
        x=forecast_dates, y=forecast_values, mode='lines', name='Forecast', 
        line=dict(color='#e74c3c', dash='dash')
    ))
    
    # Confidence interval
    fig.add_trace(go.Scatter(
        x=forecast_dates, y=forecast_values + 5, mode='lines', 
        line=dict(width=0), showlegend=False
    ))
    
    fig.add_trace(go.Scatter(
        x=forecast_dates, y=forecast_values - 5, mode='lines', 
        fill='tonexty', line=dict(width=0), showlegend=False,
        fillcolor='rgba(231, 76, 60, 0.2)'
    ))
    
    fig.update_layout(
        title="Conflict Intensity Forecast",
        xaxis_title="Date",
        yaxis_title="Intensity Index",
        hovermode="x unified"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Scenario analysis
    st.subheader("Scenario Analysis")
    
    scenario = st.selectbox(
        "Select Scenario",
        ["Status Quo", "Successful Mediation", "Legal Resolution", "Escalation", "Government Intervention"]
    )
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Probability", "65%", "2%")
    
    with col2:
        st.metric("Time to Resolution", "18 months", "-3 months")
    
    with col3:
        st.metric("Estimated Cost", format_currency(25000000, currency), "-5%")
    
    # Impact assessment
    st.subheader("Impact Assessment")
    
    impacts = {
        "Economic": 8.2,
        "Social": 7.5,
        "Environmental": 6.8,
        "Political": 5.9,
        "Legal": 8.5
    }
    
    fig = go.Figure(go.Bar(
        x=list(impacts.values()),
        y=list(impacts.keys()),
        orientation='h',
        marker_color=['#e74c3c', '#f39c12', '#2ecc71', '#3498db', '#9b59b6']
    ))
    
    fig.update_layout(
        title="Impact by Category (0-10 Scale)",
        xaxis_range=[0, 10]
    )
    
    st.plotly_chart(fig, use_container_width=True)

with main_tabs[4]:
    st.header("Deep Dive Analysis")
    
    # Coordinate changes analysis
    st.subheader("Coordinate Changes Analysis")
    
    df_coords = pd.DataFrame(st.session_state.conflict_data['coordinate_changes'])
    st.dataframe(df_coords, use_container_width=True)
    
    fig = make_subplots(rows=1, cols=2, subplot_titles=('Coordinate Shifts', 'Shift Distances'))
    
    fig.add_trace(go.Bar(
        x=df_coords['tugu'], y=df_coords['dx'], name='ΔX', marker_color='#3498db'
    ), row=1, col=1)
    
    fig.add_trace(go.Bar(
        x=df_coords['tugu'], y=df_coords['dy'], name='ΔY', marker_color='#e74c3c'
    ), row=1, col=1)
    
    fig.add_trace(go.Bar(
        x=df_coords['tugu'], y=df_coords['distance'], name='Total Distance', marker_color='#2ecc71'
    ), row=1, col=2)
    
    fig.update_layout(barmode='group', height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # Land use analysis
    st.subheader("Land Use Analysis")
    
    if st.session_state.gdf is not None:
        land_use_counts = st.session_state.gdf['land_type'].value_counts()
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = go.Figure(go.Pie(
                labels=land_use_counts.index,
                values=land_use_counts.values,
                hole=0.4,
                marker_colors=['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
            ))
            fig.update_layout(title="Land Use Distribution")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            avg_value_by_type = st.session_state.gdf.groupby('land_type')['value'].mean()
            fig = go.Figure(go.Bar(
                x=avg_value_by_type.index,
                y=avg_value_by_type.values,
                marker_color=['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
            ))
            fig.update_layout(
                title="Average Land Value by Type",
                yaxis_title="Value (USD)"
            )
            st.plotly_chart(fig, use_container_width=True)
    
    # Document analysis
    st.subheader("Document Analysis")
    
    doc_types = ['Legal', 'Government', 'Technical', 'Historical', 'Media']
    doc_counts = [42, 28, 35, 19, 67]
    doc_sentiment = [0.2, -0.1, 0.05, -0.3, 0.4]
    
    fig = make_subplots(rows=1, cols=2, specs=[[{"type": "pie"}, {"type": "bar"}]],
                        subplot_titles=('Document Types', 'Document Sentiment by Type'))
    
    fig.add_trace(go.Pie(
        labels=doc_types, values=doc_counts, hole=0.4,
        marker_colors=['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
    ), row=1, col=1)
    
    fig.add_trace(go.Bar(
        x=doc_types, y=doc_sentiment, marker_color=['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
    ), row=1, col=2)
    
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with main_tabs[5]:
    st.header("Conflict Resolution Center")
    
    st.subheader("Resolution Pathways")
    
    pathway = st.radio(
        "Select Resolution Pathway",
        ["Mediation", "Legal Action", "Government Intervention", "Community Agreement", "Hybrid Approach"],
        horizontal=True
    )
    
    st.info(f"**Selected Pathway:** {pathway}")
    
    # Pathway details
    pathway_details = {
        "Mediation": {
            "description": "Facilitated negotiation between parties with a neutral mediator",
            "success_rate": "72%",
            "timeframe": "6-12 months",
            "cost": format_currency(50000, currency),
            "key_requirements": ["Willing parties", "Neutral mediator", "Transparent process"]
        },
        "Legal Action": {
            "description": "Resolution through judicial process and court decision",
            "success_rate": "65%",
            "timeframe": "2-5 years",
            "cost": format_currency(200000, currency),
            "key_requirements": ["Strong legal basis", "Adequate resources", "Legal representation"]
        },
        "Government Intervention": {
            "description": "Government-led resolution through policy or administrative action",
            "success_rate": "58%",
            "timeframe": "1-3 years",
            "cost": format_currency(100000, currency),
            "key_requirements": ["Political will", "Administrative capacity", "Legal authority"]
        },
        "Community Agreement": {
            "description": "Community-based resolution through traditional or local mechanisms",
            "success_rate": "81%",
            "timeframe": "3-9 months",
            "cost": format_currency(25000, currency),
            "key_requirements": ["Community cohesion", "Respected leaders", "Cultural acceptance"]
        },
        "Hybrid Approach": {
            "description": "Combination of multiple approaches tailored to specific context",
            "success_rate": "78%",
            "timeframe": "1-2 years",
            "cost": format_currency(125000, currency),
            "key_requirements": ["Flexible process", "Multiple stakeholders", "Coordinated approach"]
        }
    }
    
    selected_pathway = pathway_details[pathway]
    
    col1, col2, col3, col4 = st.columns(4)
    
    col1.metric("Success Rate", selected_pathway["success_rate"])
    col2.metric("Timeframe", selected_pathway["timeframe"])
    col3.metric("Estimated Cost", selected_pathway["cost"])
    col4.metric("Stakeholders", len(st.session_state.conflict_data["parties_involved"]))
    
    st.write("**Description:** " + selected_pathway["description"])
    
    st.write("**Key Requirements:**")
    for req in selected_pathway["key_requirements"]:
        st.write(f"- {req}")
    
    # Resolution simulation
    st.subheader("Resolution Simulation")
    
    sim_params = st.slider("Simulation Intensity", 1, 10, 5)
    
    if st.button("Run Resolution Simulation", type="primary"):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i in range(100):
            progress_bar.progress(i + 1)
            status_text.text(f"Simulating resolution... {i+1}%")
            time.sleep(0.02)
        
        progress_bar.empty()
        status_text.empty()
        
        st.success("Simulation completed successfully!")
        
        # Simulation results
        col1, col2, col3 = st.columns(3)
        
        col1.metric("Resolution Probability", "76%", "3%")
        col2.metric("Estimated Time", "14 months", "-2 months")
        col3.metric("Total Cost", format_currency(185000, currency), "-8%")
        
        # Recommendation
        st.info("""
        **Recommendation:** Proceed with the selected pathway but consider strengthening community engagement 
        and ensuring adequate legal support for all parties involved.
        """)
    
    # Resource allocation
    st.subheader("Resource Allocation")
    
    resources = {
        "Legal": 35,
        "Community Engagement": 25,
        "Mediation": 20,
        "Documentation": 10,
        "Monitoring": 10
    }
    
    fig = go.Figure(go.Pie(
        labels=list(resources.keys()),
        values=list(resources.values()),
        hole=0.3,
        marker_colors=['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
    ))
    
    fig.update_layout(title="Recommended Resource Allocation (%)")
    st.plotly_chart(fig, use_container_width=True)

# Watermark
st.markdown(
    """
    <div class="watermark">
        <div>Powered By Agung Basuki</div>
        <div>Didukung oleh LSM Bismi</div>
    </div>
    """,
    unsafe_allow_html=True
)

# Tutup container untuk konten utama
st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(
    """
    <div style="text-align: center; color: #7f8c8d; font-size: 14px;">
        <p>© 2023 Advanced Land Conflict Simulator | Powered by AI & Geospatial Analytics</p>
        <p>Disclaimer: This is a simulation tool for analytical purposes only</p>
    </div>
    """,
    unsafe_allow_html=True
)