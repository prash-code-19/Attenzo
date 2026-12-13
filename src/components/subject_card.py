import streamlit as st
def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="background:#FFFFFF; border-left:8px solid #EC4899; box-shadow:0 10px 30px rgba(51,65,85,0.10); padding:25px; border-radius:20px; border:1px solid #E0E7FF; margin-bottom:20px;">
        <h3 style="margin:0; color:#1E293B; font-size:1.5rem;">{name}</h3>
        <p style="color:#475569; margin:10px 0;">Code: <span style="background:#EEF2FF; color:#4338CA; padding:3px 9px; border-radius:6px;">{code}</span> | Section: {section}</p>
        
        """
    
    if stats:
        html+= """
        <div style="display:flex; gap:8px; flex-wrap:wrap;">
        """
        for icon, label, value in stats:
            html+= f'<div style="background:#FDF2F8; color:#475569; padding:5px 12px; border-radius:12px; font-size:0.9rem;">{icon} <b style="color:#BE185D;">{value}</b> {label}</div>'
        
        html+= "</div>"

    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()