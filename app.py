# #1st option#####################################################################
# ##################################################################################

# import streamlit as st
# import pandas as pd
# import google.generativeai as genai
# import os
# import json
# from dotenv import load_dotenv

# # --- INITIAL SETUP ---
# load_dotenv()
# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
# model = genai.GenerativeModel("models/gemini-2.5-flash")

# st.set_page_config(page_title="SkyBound AI | Live Travel Agent", page_icon="✈️", layout="wide")

# # Custom CSS for the "Travel Portal" look
# st.markdown("""
#     <style>
#     .stButton>button { width: 100%; border-radius: 5px; background-color: #0078ff; color: white; font-weight: bold; }
#     .result-card { background-color: white; padding: 20px; border-radius: 10px; border-left: 5px solid #0078ff; box-shadow: 2px 2px 10px rgba(0,0,0,0.05); margin-bottom: 15px; }
#     .out-of-budget { border-left: 5px solid #dc3545 !important; background-color: #fff5f5; }
#     .itinerary-day { background-color: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 10px; border: 1px solid #eee; }
#     .place-img { border-radius: 10px; width: 100%; height: 200px; object-fit: cover; }
#     </style>
#     """, unsafe_allow_html=True)

# # --- AI AGENT LOGIC ---
# def fetch_travel_data(source, dest, budget, nights):
#     prompt = f"""
#     Act as a professional travel agent. Provide a travel plan for a trip from {source} to {dest} for {nights} nights.
#     The total trip budget is ₹{budget}.
    
#     Return the response ONLY as a JSON object with the following structure:
#     {{
#         "flights": [{{ "airline": "", "time": "", "price": 0, "id": "FL01" }}],
#         "hotels": [{{ "name": "", "price_per_night": 0, "stars": 5, "amenities": [] }}],
#         "attractions": [{{ "name": "", "description": "", "rating": 4.5, "img_keyword": "famous landmark name" }}],
#         "itinerary": [{{ "day": 1, "activities": "", "tips": "mention opening/closing times if specific" }}]
#     }}
#     Ensure flight and hotel prices are realistic for 2026.
#     """
#     response = model.generate_content(prompt)
#     # Clean the response to ensure it's valid JSON
#     clean_json = response.text.replace("```json", "").replace("```", "").strip()
#     return json.loads(clean_json)

# # --- UI LAYOUT ---
# st.title("🌎 SkyBound AI Agent")
# st.caption("Powered by Gemini 1.5 Flash • Real-time Travel Intelligence")

# with st.container():
#     c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
#     with c1: src = st.text_input("🛫 From", "Hyderabad")
#     with c2: dst = st.text_input("🛬 To", "Paris")
#     with c3: total_budget = st.number_input("💰 Total Budget (₹)", 1000, 500000, 50000, step=100)
#     with c4: nights = st.number_input("🌙 Nights", 1, 30, 3)
    
#     search_clicked = st.button("Generate My Personalized Trip")

# if search_clicked:
#     with st.spinner(f"Agent is searching for the best deals in {dst}..."):
#         try:
#             data = fetch_travel_data(src, dst, total_budget, nights)
            
#             # --- BUDGET LOGIC ---
#             cheapest_flight = min([f['price'] for f in data['flights']]) if data['flights'] else 0
#             remaining_bal = total_budget - cheapest_flight
            
#             st.success(f"Trip generated! Flight: ₹{cheapest_flight} | Remaining for Stay: ₹{remaining_bal}")
            
#             col_left, col_right = st.columns([2, 1])

#             with col_left:
#                 # FLIGHTS
#                 st.subheader("✈️ Suggested Flights")
#                 for f in data['flights']:
#                     st.markdown(f"""<div class="result-card">
#                         <b>{f['airline']}</b> • {f['id']}<br>
#                         <span style="font-size:1.2em;">{f['time']}</span> 
#                         <span style="float:right; font-weight:bold; color:#0078ff;">₹{f['price']}</span>
#                     </div>""", unsafe_allow_html=True)

#                 # HOTELS
#                 st.subheader("🏨 Accommodation Options")
#                 for h in data['hotels']:
#                     total_h = h['price_per_night'] * nights
#                     is_over = total_h > remaining_bal
#                     card_style = "out-of-budget" if is_over else ""
#                     st.markdown(f"""<div class="result-card {card_style}">
#                         <div style="display:flex; justify-content:space-between;">
#                             <b>{h['name']}</b>
#                             <span style="color:{'#dc3545' if is_over else '#28a745'}; font-weight:bold;">
#                                 {'⚠️ Over Budget' if is_over else '✅ Within Budget'}
#                             </span>
#                         </div>
#                         <small>{"⭐" * h['stars']} • {", ".join(h['amenities'])}</small><br>
#                         <div style="margin-top:10px;">
#                             ₹{h['price_per_night']}/night → <b>Total: ₹{total_h}</b>
#                         </div>
#                     </div>""", unsafe_allow_html=True)

#                 # ITINERARY
#                 st.subheader("📅 Day-Wise Travel Plan")
#                 for day in data['itinerary']:
#                     with st.expander(f"Day {day['day']}: Explore"):
#                         st.write(day['activities'])
#                         if day['tips']:
#                             st.info(f"💡 Pro Tip: {day['tips']}")

#             with col_right:
#                 # ATTRACTIONS & PHOTOS
#                 st.subheader("📍 Places to See")
#                 for p in data['attractions']:
#                     # Fetching a real photo using Unsplash Source
#                     img_url = f"https://images.unsplash.com/photo-1502602898657-3e91760cbb34?auto=format&fit=crop&w=400&q=80" # Default
#                     # In a real app, we use p['img_keyword'] to query Unsplash API. 
#                     # For this demo, we'll use a dynamic keyword-based image URL:
#                     dynamic_img = f"https://loremflickr.com/400/250/{p['img_keyword'].replace(' ', '')}"
                    
#                     st.image(dynamic_img, caption=p['name'], use_container_width=True)
#                     st.markdown(f"**{p['name']}**")
#                     st.caption(p['description'])
#                     st.divider()

#         except Exception as e:
#             st.error(f"The Agent encountered an error: {e}")
#             st.info("Try a different destination or check your API key.")

# ##################################################################################
# ##################################################################################


# ##################################################################################
# ##################################################################################
#Second option#
###############
import streamlit as st
import pandas as pd
import google.generativeai as genai
import os
import json
import re
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('models/gemini-2.5-flash')

# --- CONFIG & CSS ---
st.set_page_config(page_title="SkyBound AI", layout="wide")

st.markdown("""
    <style>
    .stButton>button { border-radius: 8px; background-color: #0078ff; color: white; font-weight: bold; }
    .card { background: white; padding: 20px; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 20px; border: 1px solid #eee; }
    .attraction-card { background: #fff; border-radius: 12px; overflow: hidden; border: 1px solid #eee; margin-bottom: 20px; }
    .img-container { height: 200px; width: 100%; overflow: hidden; position: relative; }
    .img-container img { width: 100%; height: 100%; object-fit: cover; }
    .label-overlay { position: absolute; bottom: 0; background: rgba(0,0,0,0.6); color: white; width: 100%; padding: 5px 10px; font-size: 0.9em; }
    </style>
    """, unsafe_allow_html=True)

# --- UTILS ---
def extract_json(text):
    match = re.search(r'\{.*\}', text, re.DOTALL)
    return json.loads(match.group()) if match else None

def get_initial_data(src, dst, budget, nights):
    prompt = f"""
    Provide real-world travel options for a trip from {src} to {dst} for {nights} nights with a ₹{budget} budget.
    Return JSON:
    {{
        "flights": [{{"airline": "", "price": 0, "time": "10:00 AM"}}],
        "hotels": [{{"name": "", "price_per_night": 0, "stars": 4, "is_in_budget": true}}],
        "attractions": [{{"name": "Eiffel Tower", "desc": "Iconic iron tower", "keyword": "Eiffel Tower Paris"}}]
    }}
    Important: The 'keyword' for attractions must be the SPECIFIC name + city to ensure correct image fetching.
    """
    res = model.generate_content(prompt)
    return extract_json(res.text)

def get_final_itinerary(src, dst, budget, nights, chosen_places=None):
    places_str = ", ".join(chosen_places) if chosen_places else "Top landmarks"
    prompt = f"""
    Create an OPTIMAL travel route in {dst} for {nights} nights.
    Budget: ₹{budget}. Chosen Places: {places_str}.
    
    LOGIC RULES:
    1. PATH OPTIMIZATION: Group attractions by geographic proximity (neighborhoods). 
    2. NO BACKTRACKING: Do not suggest traveling from North to South and back to North in one day.
    3. Include: Flight cost, Hotel total, and Daily Expenses (Food/Local Transport).
    
    Return JSON:
    {{
        "flight_final": {{"airline": "", "price": 0}},
        "hotel_final": {{"name": "", "total_price": 0}},
        "daily_exp": 0,
        "days": [{{"day": 1, "route": "Place A -> Place B -> Place C", "plan": "...", "tips": ""}}]
    }}
    """
    res = model.generate_content(prompt)
    return extract_json(res.text)

# --- APP FLOW ---
if 'step' not in st.session_state: st.session_state.step = 1

st.title("🌎 SkyBound AI Agent")

# STEP 1: INPUTS
if st.session_state.step == 1:
    with st.container():
        c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
        src = c1.text_input("🛫 From", "Hyderabad")
        dst = c2.text_input("🛬 To", "Delhi")
        budget = c3.number_input("💰 Budget (₹)", 5000, 500000, 15000, step=100)
        nights = c4.number_input("🌙 Nights", 1, 14, 2)
        if st.button("Check Availability"):
            with st.spinner("Fetching flights and hotels..."):
                st.session_state.data = get_initial_data(src, dst, budget, nights)
                st.session_state.inputs = {"src": src, "dst": dst, "budget": budget, "nights": nights}
                st.session_state.step = 2
                st.rerun()

# STEP 2: FLIGHTS, HOTELS, & SELECTION
elif st.session_state.step == 2:
    # 1. Top Section: Flights & Hotels
    st.subheader("✈️ Flight & 🏨 Hotel Options")
    col_f, col_h = st.columns(2)
    
    with col_f:
        for f in st.session_state.data['flights']:
            st.markdown(f"""<div class='card'><b>{f['airline']}</b><br>₹{f['price']} | {f['time']}</div>""", unsafe_allow_html=True)
    
    with col_h:
        for h in st.session_state.data['hotels']:
            color = "#28a745" if h['is_in_budget'] else "#dc3545"
            status = "In Budget" if h['is_in_budget'] else "Over Budget"
            st.markdown(f"""<div class='card'><b>{h['name']}</b> ({h['stars']}⭐)<br>₹{h['price_per_night']}/night | <span style='color:{color}'>{status}</span></div>""", unsafe_allow_html=True)

    st.divider()

    # 2. Middle Section: The Choice
    st.subheader("📍 Where do you want to go?")
    col_choice1, col_choice2 = st.columns(2)
    with col_choice1:
        user_picks = st.multiselect("Pick specific places:", [a['name'] for a in st.session_state.data['attractions']])
    with col_choice2:
        st.write("--- or ---")
        ai_auto = st.checkbox("Let AI decide the best optimal route for me")

    # 3. Bottom Section: Images with Labels
    st.write("### Preview of Attractions")
    cols = st.columns(4)
    for idx, att in enumerate(st.session_state.data['attractions']):
        with cols[idx % 4]:
            # Improved Keyword strategy for related photos
            # Using keyword + city ensures LoremFlickr/Unsplash finds the right place
            img_url = f"https://loremflickr.com/400/300/{att['keyword'].replace(' ', '')}"
            st.markdown(f"""
            <div class="attraction-card">
                <div class="img-container">
                    <img src="{img_url}">
                    <div class="label-overlay">{att['name']}</div>
                </div>
                <div style="padding:10px;"><small>{att['desc']}</small></div>
            </div>
            """, unsafe_allow_html=True)

    if st.button("Generate My Optimized Final Plan"):
        st.session_state.final_places = None if ai_auto else user_picks
        st.session_state.step = 3
        st.rerun()

# STEP 3: FINAL OPTIMIZED PAGE
elif st.session_state.step == 3:
    with st.spinner("Optimizing your route for zero backtracking..."):
        plan = get_final_itinerary(
            st.session_state.inputs['src'], 
            st.session_state.inputs['dst'], 
            st.session_state.inputs['budget'], 
            st.session_state.inputs['nights'],
            st.session_state.final_places
        )

    st.header(f"🏁 Final Itinerary: {st.session_state.inputs['dst']}")
    
    # Clean Budget Row
    c1, c2, c3, c4 = st.columns(4)
    total_cost = plan['flight_final']['price'] + plan['hotel_final']['total_price'] + plan['daily_exp']
    c1.metric("Flight", f"₹{plan['flight_final']['price']}")
    c2.metric("Hotel", f"₹{plan['hotel_final']['total_price']}")
    c3.metric("Daily Exp.", f"₹{plan['daily_exp']}")
    c4.metric("Grand Total", f"₹{total_cost}", delta=st.session_state.inputs['budget'] - total_cost)

    st.divider()

    # Clean Day-wise Plan
    for d in plan['days']:
        st.subheader(f"📅 Day {d['day']}")
        st.info(f"🛣️ **Optimal Route:** {d['route']}")
        st.write(d['plan'])
        if d['tips']: st.caption(f"💡 Pro Tip: {d['tips']}")
        st.markdown("---")

    if st.button("Modify Search"):
        st.session_state.step = 1
        st.rerun()


# ##################################################################################
# ##################################################################################