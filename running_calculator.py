import streamlit as st

st.title("🏃 Running Calculator with Hours, Minutes, and Seconds")

st.markdown("Enter **any two values** – the third will be calculated automatically.")

# --- Speed and distance inputs ---
col1, col2 = st.columns(2)
with col1:
    speed = st.number_input("Speed (km/h)", min_value=0.0, step=0.1)
with col2:
    distance = st.number_input("Distance (km)", min_value=0.0, step=0.01)

# --- Time inputs ---
st.subheader("⏱ Running Time")
c1, c2, c3 = st.columns(3)
with c1:
    hours = st.number_input("Hours", min_value=0, step=1)
with c2:
    minutes = st.number_input("Minutes", min_value=0, step=1)
with c3:
    seconds = st.number_input("Seconds", min_value=0, step=1)

# Convert time to hours and seconds
total_seconds = hours * 3600 + minutes * 60 + seconds
total_minutes = total_seconds / 60
total_hours = total_seconds / 3600 if total_seconds > 0 else 0

# --- Calculation logic ---
if speed > 0 and total_seconds > 0 and distance == 0:
    distance = speed * total_hours
elif distance > 0 and total_seconds > 0 and speed == 0:
    speed = distance / total_hours
elif speed > 0 and distance > 0 and total_seconds == 0:
    total_hours = distance / speed
    total_minutes = total_hours * 60
    total_seconds = total_minutes * 60
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)
    seconds = int(total_seconds % 60)

# Calculate pace (min/km)
pace_min_per_km = None
if distance > 0 and total_seconds > 0:
    pace_min_per_km = (total_seconds / 60) / distance

# --- Output ---
st.subheader("📊 Results")
st.write(f"**Speed:** {speed:.2f} km/h" if speed else "Speed: -")
st.write(f"**Distance:** {distance:.2f} km" if distance else "Distance: -")
if total_seconds > 0:
    st.write(f"**Time:** {hours}h {minutes}m {seconds}s")
else:
    st.write("Time: -")

if pace_min_per_km:
    min_part = int(pace_min_per_km)
    sec_part = int((pace_min_per_km - min_part) * 60)
    st.write(f"**Pace:** {min_part}:{sec_part:02d} min/km")
else:
    st.write("Pace: -")
