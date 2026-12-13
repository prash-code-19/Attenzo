import streamlit as st

def header_home():

   logo_url = "http://i.ibb.co/YTYGn5qV/logo.png"

   st.markdown(f"""
      <div style = "display: flex; flex-direction: column; align-items:center; justify-content: center; margin-bottom:30px; margin-top:30px">
         <img src='{logo_url}' style='height:100px;' />
         <h1 style="text-align:center; color:#FFFFFF; text-shadow:0 3px 12px rgba(30,41,59,0.25);">ATTENZO</h1>
         
      </div>

               """, unsafe_allow_html=True)

def header_dashboard():

   logo_url = "http://i.ibb.co/YTYGn5qV/logo.png"

   st.markdown(f"""
      <div style = "display: flex; align-items:center; justify-content: center; gap:10px;">
         <img src='{logo_url}' style='height:85px;' />
         <h2 style="text-align:left; color:#4338CA;">ATTENZO</h2>
         
      </div>

               """, unsafe_allow_html=True)