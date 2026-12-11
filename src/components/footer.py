import streamlit as st

def footer_home():

   # logo_url = "http://i.ibb.co/YTYGn5qV/logo.png"

   st.markdown(f"""
      <div style = "display: flex; margin-top:2rem; agap:6px; justify-content: center; items-align:center;">
         <p style="font-width:bold; color:white">Created while learning AI/ML with Apna College</p>
      </div>

               """, unsafe_allow_html=True)

def footer_dashboard():

   # logo_url = "http://i.ibb.co/YTYGn5qV/logo.png"

   st.markdown(f"""
      <div style = "display: flex; margin-top:2rem; gap:6px; justify-content: center; items-align:center;">
         <p style="font-width: bold; color:black">Created while learning AI/ML with Apna College</p>
      </div>

               """, unsafe_allow_html=True)