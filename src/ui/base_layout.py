import streamlit as st

def style_background_home():
   st.markdown("""

      <style>
         .stApp {
            background: linear-gradient(135deg, #4338CA 0%, #6366F1 55%, #818CF8 100%) !important;
         }

         .stApp div[data-testid="stColumn"] {
            background: rgba(255, 255, 255, 0.96) !important;
            border: 1px solid rgba(255, 255, 255, 0.7) !important;
            box-shadow: 0 18px 45px rgba(30, 41, 59, 0.18) !important;
            padding: 2.25rem !important;
            border-radius: 2rem !important;
         }

         .stApp div[data-testid="stColumn"] h2 {
            color: #1E293B !important;
         }

         .stApp div[data-testid="stColumn"] p {
            color: #475569 !important;
         }
      </style>
               """
               ,unsafe_allow_html=True)


def style_background_dashboard():
   st.markdown("""

      <style>

         .stApp {
            background: #F4F6FF !important;
            color: #1E293B !important;
         }
      </style>
               """
               ,unsafe_allow_html=True)


def style_base_layout():
   st.markdown("""

      <style>
         #MainMenu, footer, header {
            visibility: hidden;
         }

         .block-container {
            padding-top: 1.5rem !important;
            padding-bottom: 2rem !important;
         }

         h1 {
            font-family: 'Arial Black', 'Trebuchet MS', sans-serif !important;
            font-size: 3.5rem !important;
            line-height: 1.1 !important;
            margin-bottom: 0rem !important;
            color: #1E293B !important;
         }

         h2 {
            font-family: 'Arial Black', 'Trebuchet MS', sans-serif !important;
            font-size: 2rem !important;
            line-height: 1.05 !important;
            margin-bottom: 0rem !important;
            color: #1E293B !important;
         }

         h3, h4, p, label, span {
            font-family: 'Trebuchet MS', Arial, sans-serif;
         }

         button,
         button[kind="primary"],
         button[data-testid="stBaseButton-primary"] {
            background: #5865F2 !important;
            border: 1px solid #5865F2 !important;
            border-radius: 1.5rem !important;
            color: #FFFFFF !important;
            padding: 10px 20px !important;
            transition: transform 0.2s ease-in-out, box-shadow 0.2s ease-in-out !important;
         }

         button[kind="secondary"],
         button[data-testid="stBaseButton-secondary"] {
            background: #EB459E !important;
            border: 1px solid #EB459E !important;
            color: #FFFFFF !important;
         }

         button[kind="tertiary"],
         button[data-testid="stBaseButton-tertiary"] {
            background: #000000 !important;
            border: 1px solid #000000 !important;
            color: #FFFFFF !important;
         }

         button:hover {
            box-shadow: 0 8px 18px rgba(30, 41, 59, 0.22) !important;
            transform: translateY(-1px) !important;
         }

         div[data-testid="stAlert"] {
            border-radius: 1rem !important;
         }

         hr {
            border-color: #C7D2FE !important;
         }
      </style>
               """
               ,unsafe_allow_html=True)