"""Clary's Money -- Gold Quote & Lead Generation Demo"""
import streamlit as st
import datetime
import json
import os

st.set_page_config(
    page_title="Clary's Money | Get a Gold Quote",
    page_icon="💰",
    layout="centered",
)

# Brand CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #f8f6f0;
}

div[data-testid="stForm"] {
    background: white;
    padding: 2rem;
    border-radius: 16px;
    border: 1px solid #e0ddd5;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
}

.hero-banner {
    background: linear-gradient(135deg, #1a4d3a 0%, #2d6a4f 100%);
    padding: 2.5rem 2rem;
    border-radius: 16px;
    margin-bottom: 1.5rem;
    text-align: center;
}

.hero-banner h1 {
    color: #e88d2a;
    font-size: 2.2rem;
    font-weight: 800;
    margin: 0 0 0.3rem 0;
    letter-spacing: -0.5px;
}

.hero-banner p {
    color: #ffffff;
    font-size: 1.1rem;
    margin: 0;
    opacity: 0.9;
}

.gold-price-card {
    background: linear-gradient(135deg, #e88d2a 0%, #d4791a 100%);
    padding: 1.2rem 1.5rem;
    border-radius: 12px;
    margin-bottom: 1.5rem;
    text-align: center;
}

.gold-price-card .label {
    color: rgba(255,255,255,0.85);
    font-size: 0.85rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin: 0;
}

.gold-price-card .price {
    color: white;
    font-size: 2rem;
    font-weight: 800;
    margin: 0.2rem 0;
}

.gold-price-card .note {
    color: rgba(255,255,255,0.75);
    font-size: 0.75rem;
    margin: 0;
}

.trust-badges {
    display: flex;
    justify-content: center;
    gap: 2rem;
    margin-bottom: 1.5rem;
    flex-wrap: wrap;
}

.badge {
    background: white;
    padding: 0.8rem 1.2rem;
    border-radius: 10px;
    text-align: center;
    border: 1px solid #e0ddd5;
    min-width: 140px;
}

.badge .icon {
    font-size: 1.5rem;
    margin-bottom: 0.2rem;
}

.badge .text {
    color: #1a4d3a;
    font-size: 0.8rem;
    font-weight: 600;
    margin: 0;
}

.section-title {
    color: #1a4d3a;
    font-size: 1.3rem;
    font-weight: 700;
    margin-bottom: 0.5rem;
}

.section-subtitle {
    color: #666;
    font-size: 0.95rem;
    margin-bottom: 1rem;
}

.success-box {
    background: linear-gradient(135deg, #1a4d3a 0%, #2d6a4f 100%);
    padding: 2rem;
    border-radius: 16px;
    text-align: center;
}

.success-box h2 {
    color: #e88d2a;
    font-size: 1.6rem;
    margin: 0 0 0.5rem 0;
}

.success-box p {
    color: white;
    font-size: 1rem;
    margin: 0.3rem 0;
}

.how-it-works {
    display: flex;
    justify-content: center;
    gap: 1rem;
    margin: 1.5rem 0;
    flex-wrap: wrap;
}

.step-card {
    background: white;
    padding: 1.2rem;
    border-radius: 12px;
    text-align: center;
    border: 1px solid #e0ddd5;
    flex: 1;
    min-width: 150px;
    max-width: 200px;
}

.step-card .num {
    background: #e88d2a;
    color: white;
    width: 32px;
    height: 32px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.9rem;
    margin-bottom: 0.5rem;
}

.step-card .step-title {
    color: #1a4d3a;
    font-weight: 700;
    font-size: 0.9rem;
    margin: 0;
}

.step-card .step-desc {
    color: #888;
    font-size: 0.75rem;
    margin: 0.3rem 0 0 0;
}

.footer-bar {
    background: #1a4d3a;
    padding: 1.2rem;
    border-radius: 12px;
    text-align: center;
    margin-top: 2rem;
}

.footer-bar p {
    color: #ccc;
    font-size: 0.8rem;
    margin: 0.2rem 0;
}

.footer-bar a {
    color: #e88d2a;
    text-decoration: none;
    font-weight: 600;
}

/* Style selectbox and inputs */
div[data-baseweb="select"] > div {
    border-radius: 8px !important;
}

.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    border-radius: 8px !important;
}

button[kind="primaryFormSubmit"],
button[type="submit"] {
    background-color: #e88d2a !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 2rem !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    width: 100% !important;
}

button[kind="primaryFormSubmit"]:hover,
button[type="submit"]:hover {
    background-color: #d4791a !important;
}
</style>
""", unsafe_allow_html=True)

# --- Hero ---
st.markdown("""
<div class="hero-banner">
    <h1>CLARY'S MONEY</h1>
    <p>Hialeah's Most Trusted Family-Owned Gold Buyer & Pawn Shop</p>
</div>
""", unsafe_allow_html=True)

# --- Gold Price Card ---
st.markdown("""
<div class="gold-price-card">
    <p class="label">Today's Gold Spot Price</p>
    <p class="price">$3,114.20 / oz</p>
    <p class="note">Updated daily &bull; Prices vary by karat and weight</p>
</div>
""", unsafe_allow_html=True)

# --- Trust Badges ---
st.markdown("""
<div class="trust-badges">
    <div class="badge">
        <div class="icon">⭐</div>
        <p class="text">5.0 Google Rating</p>
    </div>
    <div class="badge">
        <div class="icon">🏠</div>
        <p class="text">25+ Years Family-Owned</p>
    </div>
    <div class="badge">
        <div class="icon">🔒</div>
        <p class="text">100% Secure</p>
    </div>
    <div class="badge">
        <div class="icon">💬</div>
        <p class="text">Hablamos Espanol</p>
    </div>
</div>
""", unsafe_allow_html=True)

# --- How it works ---
st.markdown("""
<div class="how-it-works">
    <div class="step-card">
        <div class="num">1</div>
        <p class="step-title">Submit Your Info</p>
        <p class="step-desc">Fill out the form below with a photo of your gold</p>
    </div>
    <div class="step-card">
        <div class="num">2</div>
        <p class="step-title">Get a Quote</p>
        <p class="step-desc">We'll call you with a fair, no-obligation quote</p>
    </div>
    <div class="step-card">
        <div class="num">3</div>
        <p class="step-title">Get Paid</p>
        <p class="step-desc">Walk in, verify, and leave with cash in hand</p>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Quote Form ---
st.markdown('<p class="section-title">Get a Free Gold Quote</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="section-subtitle">Upload a photo of your gold and we\'ll call you with a quote. '
    'No obligation, no pressure.</p>',
    unsafe_allow_html=True,
)

with st.form("gold_quote_form"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Your Name *", placeholder="e.g. Maria Garcia")
    with col2:
        phone = st.text_input("Phone Number *", placeholder="(305) 555-1234")

    email = st.text_input("Email (optional)", placeholder="your@email.com")

    col3, col4 = st.columns(2)
    with col3:
        item_type = st.selectbox(
            "What are you selling? *",
            [
                "Select item type...",
                "Gold Chain / Necklace",
                "Gold Ring",
                "Gold Bracelet",
                "Gold Earrings",
                "Gold Coins",
                "Gold Bars / Bullion",
                "Mixed Gold Jewelry",
                "Watch (Rolex, etc.)",
                "Other Jewelry",
                "Other",
            ],
        )
    with col4:
        karat = st.selectbox(
            "Karat (if known)",
            ["Not Sure", "10K", "14K", "18K", "22K", "24K"],
        )

    description = st.text_area(
        "Tell us about your item (optional)",
        placeholder="e.g. 14K gold chain, about 20 grams, bought 5 years ago...",
        height=80,
    )

    photo = st.file_uploader(
        "Upload a photo of your item",
        type=["jpg", "jpeg", "png", "heic", "webp"],
        help="A clear photo helps us give a more accurate quote",
    )

    preferred_contact = st.radio(
        "How should we contact you?",
        ["Phone Call", "WhatsApp", "Either is fine"],
        horizontal=True,
    )

    submitted = st.form_submit_button("Get My Free Quote", use_container_width=True)

    if submitted:
        if not name or not phone or item_type == "Select item type...":
            st.error("Please fill in your name, phone number, and item type.")
        else:
            lead = {
                "name": name,
                "phone": phone,
                "email": email,
                "item_type": item_type,
                "karat": karat,
                "description": description,
                "preferred_contact": preferred_contact,
                "has_photo": photo is not None,
                "timestamp": datetime.datetime.now().isoformat(),
            }

            # Save lead locally (demo purposes)
            leads_dir = "leads"
            os.makedirs(leads_dir, exist_ok=True)
            filename = f"{leads_dir}/lead_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(filename, "w") as f:
                json.dump(lead, f, indent=2)

            st.markdown("""
            <div class="success-box">
                <h2>Quote Request Received!</h2>
                <p>Thank you, <strong>{}</strong>. We got your request.</p>
                <p>We'll contact you within <strong>1 business day</strong> with your quote.</p>
                <p style="margin-top: 1rem; color: #e88d2a; font-weight: 600;">
                    Clary's Money &mdash; Fair Prices, Fast Cash, Family Trust
                </p>
            </div>
            """.format(name), unsafe_allow_html=True)

# --- Footer ---
st.markdown("""
<div class="footer-bar">
    <p><strong style="color: #e88d2a;">Clary's Money</strong> &bull; 1550 W 84th St #32, Hialeah, FL 33014</p>
    <p><a href="tel:3058263060">(305) 826-3060</a> &bull; Mon-Fri 10am-5pm</p>
    <p style="margin-top: 0.5rem; font-size: 0.7rem; color: #888;">
        Family-owned &bull; 25+ years serving Hialeah &bull; Se habla espanol
    </p>
</div>
""", unsafe_allow_html=True)
