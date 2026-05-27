import streamlit as st
import pickle

# Load model and vectorizer
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Page config
st.set_page_config(
    page_title="AI Spam Email Classifier",
    page_icon="📧",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #050816;
    color: white;
}

/* Title */
.main-title {
    font-size: 60px;
    font-weight: bold;
    color: white;
    margin-bottom: 10px;
}

/* Subtitle */
.sub-text {
    font-size: 22px;
    color: #d1d5db;
    margin-bottom: 30px;
}

/* Textarea */
.stTextArea textarea {
    background-color: #232533 !important;
    color: white !important;
    border-radius: 12px !important;
    border: 1px solid #374151 !important;
    font-size: 18px !important;
    min-height: 320px !important;
}

/* Button */
.stButton button {
    background-color: #111827 !important;
    color: white !important;
    border: 1px solid #374151 !important;
    border-radius: 12px !important;
    padding: 12px 30px !important;
    font-size: 18px !important;
}

.stButton button:hover {
    border: 1px solid #60a5fa !important;
    color: #60a5fa !important;
}

/* About box */
.about-box {
    background-color: #1f2937;
    padding: 25px;
    border-radius: 15px;
    margin-top: 100px;
}

/* About heading */
.about-title {
    font-size: 35px;
    font-weight: bold;
    margin-bottom: 20px;
}

/* About text */
.about-text {
    font-size: 18px;
    line-height: 1.8;
    color: #d1d5db;
}

/* Result boxes */
.safe-box {
    background-color: #064e3b;
    padding: 20px;
    border-radius: 12px;
    color: #d1fae5;
    font-size: 22px;
    margin-top: 20px;
}

.spam-box {
    background-color: #5b1d1d;
    padding: 20px;
    border-radius: 12px;
    color: #fecaca;
    font-size: 22px;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# Layout
left, right = st.columns([1, 3])

# LEFT SIDE
with left:

    st.markdown("""
    <div class="about-box">

    <div class="about-title">
    📌 About
    </div>

    <div class="about-text">

    AI-powered assistant that analyzes emails and detects:

    • Spam emails

    • Phishing attempts

    • Suspicious links

    • Banking fraud

    • Fake invoices

    • Malicious promotions

    </div>

    </div>
    """, unsafe_allow_html=True)

# RIGHT SIDE
with right:

    st.markdown(
        '<div class="main-title">📧 AI Spam Email Classifier</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-text">Analyze emails using AI to detect spam, phishing attacks, suspicious links, and fraud attempts.</div>',
        unsafe_allow_html=True
    )

    input_sms = st.text_area(
        "Enter Email Message",
        placeholder="Paste email content here..."
    )

    # BUTTON
    if st.button("Analyze Email"):

        if input_sms.strip() == "":
            st.warning("Please enter a message.")

        else:

            lower_sms = input_sms.lower()

            spam_score = 0

            spam_keywords = [
                "won", "winner", "free", "prize", "cash",
                "money", "gift", "reward", "claim",
                "urgent", "offer", "click", "lottery",
                "selected", "bonus", "congratulations",
                "verify", "verification", "secure", "pin",
                "credit card", "debit card",
                "suspended", "transaction",
                "limited", "exclusive", "confirm", "security",
                "alert", "warning",
                "bitcoin", "crypto", "investment",
                "earn", "profit", "promo"
            ]

            suspicious_phrases = [
                "you won",
                "claim now",
                "click here",
                "limited offer",
                "urgent action",
                "free money",
                "verify your account",
                "security alert",
                "confirm identity",
                "account suspended"
            ]

            safe_domains = [
                "scratch.mit.edu",
                "google.com",
                "github.com",
                "microsoft.com",
                "amazon.com",
                "paypal.com",
                "adobe.com"
            ]

            suspicious_domains = [
                "secure-docs",
                "secure-update",
                "drive-share",
                "account-verify",
                "secure-login",
                "validation.net",
                "sharepoint-doc",
                "invoice-review"
            ]

            safe_email = False

            # Keyword scoring
            for word in spam_keywords:
                if word in lower_sms:
                    spam_score += 2

            # Phrase scoring
            for phrase in suspicious_phrases:
                if phrase in lower_sms:
                    spam_score += 5

            # Safe domains
            for domain in safe_domains:
                if domain in lower_sms:
                    safe_email = True
                    spam_score -= 10

            # Suspicious domains
            for domain in suspicious_domains:
                if domain in lower_sms:
                    spam_score += 10

            # URL detection
            if "http://" in lower_sms or "https://" in lower_sms:
                spam_score += 3

            # Urgency detection
            if "24 hours" in lower_sms or "immediately" in lower_sms:
                spam_score += 3

            # Sensitive info
            if "cnic" in lower_sms or "atm pin" in lower_sms:
                spam_score += 5

            # Number detection
            if any(char.isdigit() for char in lower_sms):
                spam_score += 1

            # Winning detection
            if "won" in lower_sms and any(char.isdigit() for char in lower_sms):
                spam_score += 6

            # ML prediction
            transformed_sms = vectorizer.transform([input_sms])

            prediction = model.predict(transformed_sms)[0]

            probability = model.predict_proba(transformed_sms)[0]

            # FINAL OUTPUT
            if spam_score >= 8 and not safe_email:

                st.markdown(f'''
                <div class="spam-box">
                🚨 Spam Message Detected<br><br>
                Risk Score: {spam_score}
                </div>
                ''', unsafe_allow_html=True)

            elif prediction == 1 and spam_score >= 4 and not safe_email:

                st.markdown(f'''
                <div class="spam-box">
                🚨 Spam Message Confidence: {probability[1] * 100:.2f}%
                </div>
                ''', unsafe_allow_html=True)

            else:

                st.markdown(f'''
                <div class="safe-box">
                ✅ Safe Message Confidence: {probability[0] * 100:.2f}%
                </div>
                ''', unsafe_allow_html=True)