import streamlit as st
import folium
from streamlit_folium import st_folium
from folium import plugins
import requests
from datetime import datetime
import pandas as pd

st.set_page_config(
    page_title="OpenStreetMap Explorer",
    page_icon="🗺️",
    layout="wide"
)

st.title("🗺️ OpenStreetMap Interactive Explorer")
st.markdown("Explore the power of OpenStreetMap with interactive widgets and features!")

# Sidebar configuration
with st.sidebar:
    st.header("Map Configuration")

    # Location input
    st.subheader("📍 Location")
    lat = st.number_input("Latitude", value=40.7128, format="%.6f", help="Enter latitude coordinate")
    lon = st.number_input("Longitude", value=-74.0060, format="%.6f", help="Enter longitude coordinate")
    zoom_level = st.slider("Zoom Level", min_value=1, max_value=18, value=13)

    # Map style
    st.subheader("🎨 Map Style")
    map_style = st.selectbox(
        "Tile Layer",
        [
            "OpenStreetMap",
            "Stamen Terrain",
            "Stamen Toner",
            "Stamen Watercolor",
            "CartoDB Positron",
            "CartoDB Dark Matter"
        ]
    )

    # Features
    st.subheader("✨ Map Features")
    show_markers = st.checkbox("Show Custom Marker", value=True)
    show_circle = st.checkbox("Show Radius Circle", value=False)
    circle_radius = st.slider("Circle Radius (m)", min_value=100, max_value=5000, value=1000, step=100, disabled=not show_circle)

    show_heatmap = st.checkbox("Show Random Heatmap", value=False)
    show_minimap = st.checkbox("Show Mini Map", value=True)
    show_fullscreen = st.checkbox("Fullscreen Control", value=True)
    show_draw = st.checkbox("Drawing Tools", value=False)
    show_measure = st.checkbox("Measurement Tool", value=False)

# Create base map
tile_layers = {
    "OpenStreetMap": "OpenStreetMap",
    "Stamen Terrain": "Stamen Terrain",
    "Stamen Toner": "Stamen Toner",
    "Stamen Watercolor": "Stamen Watercolor",
    "CartoDB Positron": "CartoDB Positron",
    "CartoDB Dark Matter": "CartoDB Dark Matter"
}

m = folium.Map(
    location=[lat, lon],
    zoom_start=zoom_level,
    tiles=tile_layers[map_style]
)

# Add features based on user selection
if show_markers:
    folium.Marker(
        [lat, lon],
        popup=f"Center Point<br>Lat: {lat}<br>Lon: {lon}",
        tooltip="Click for details",
        icon=folium.Icon(color="red", icon="info-sign")
    ).add_to(m)

if show_circle:
    folium.Circle(
        [lat, lon],
        radius=circle_radius,
        popup=f"Radius: {circle_radius}m",
        color="blue",
        fill=True,
        fillOpacity=0.2
    ).add_to(m)

if show_heatmap:
    # Generate some random points around the center for demo
    import numpy as np
    heat_data = []
    for _ in range(100):
        heat_lat = lat + np.random.uniform(-0.01, 0.01)
        heat_lon = lon + np.random.uniform(-0.01, 0.01)
        heat_data.append([heat_lat, heat_lon])

    plugins.HeatMap(heat_data, radius=15).add_to(m)

if show_minimap:
    minimap = plugins.MiniMap(toggle_display=True)
    m.add_child(minimap)

if show_fullscreen:
    plugins.Fullscreen(
        position="topleft",
        title="Expand",
        title_cancel="Exit",
        force_separate_button=True
    ).add_to(m)

if show_draw:
    draw = plugins.Draw(
        export=True,
        filename="map_data.geojson",
        position="topleft",
        draw_options={
            "polyline": True,
            "rectangle": True,
            "polygon": True,
            "circle": True,
            "marker": True,
            "circlemarker": True
        }
    )
    m.add_child(draw)

if show_measure:
    plugins.MeasureControl(
        position="topleft",
        primary_length_unit="meters",
        secondary_length_unit="miles",
        primary_area_unit="sqmeters",
        secondary_area_unit="acres"
    ).add_to(m)

# Display map
col1, col2 = st.columns([3, 1])

with col1:
    st.subheader("Map View")
    map_data = st_folium(m, width=None, height=600)

with col2:
    st.subheader("Map Info")
    st.metric("Center Latitude", f"{lat:.6f}")
    st.metric("Center Longitude", f"{lon:.6f}")
    st.metric("Zoom Level", zoom_level)

    if map_data and map_data.get("last_clicked"):
        st.subheader("Last Clicked")
        clicked = map_data["last_clicked"]
        st.write(f"Lat: {clicked['lat']:.6f}")
        st.write(f"Lon: {clicked['lng']:.6f}")

# OSM Query Section
st.divider()
st.header("🔍 Query OpenStreetMap Data")

query_col1, query_col2 = st.columns(2)

with query_col1:
    query_type = st.selectbox(
        "Query Type",
        ["Nearby Amenities", "Search Location", "Reverse Geocode"]
    )

with query_col2:
    if query_type == "Nearby Amenities":
        amenity_type = st.selectbox(
            "Amenity Type",
            ["restaurant", "cafe", "hospital", "school", "bank", "atm", "pharmacy", "park"]
        )

if st.button("Execute Query", type="primary"):
    try:
        if query_type == "Nearby Amenities":
            # Query Overpass API for nearby amenities
            overpass_url = "http://overpass-api.de/api/interpreter"
            overpass_query = f"""
            [out:json];
            node
              [amenity={amenity_type}]
              (around:1000,{lat},{lon});
            out center;
            """
            response = requests.get(overpass_url, params={'data': overpass_query}, timeout=30)
            data = response.json()

            if data.get('elements'):
                st.success(f"Found {len(data['elements'])} {amenity_type}(s) nearby!")

                # Create dataframe
                results = []
                for element in data['elements'][:20]:  # Limit to 20 results
                    results.append({
                        'Name': element.get('tags', {}).get('name', 'Unnamed'),
                        'Type': amenity_type,
                        'Latitude': element.get('lat', 'N/A'),
                        'Longitude': element.get('lon', 'N/A')
                    })

                df = pd.DataFrame(results)
                st.dataframe(df, use_container_width=True)

                # Add markers to a new map
                result_map = folium.Map(location=[lat, lon], zoom_start=zoom_level)
                for element in data['elements'][:20]:
                    if 'lat' in element and 'lon' in element:
                        folium.Marker(
                            [element['lat'], element['lon']],
                            popup=element.get('tags', {}).get('name', 'Unnamed'),
                            icon=folium.Icon(color="green", icon="info-sign")
                        ).add_to(result_map)

                st_folium(result_map, width=None, height=400)
            else:
                st.warning(f"No {amenity_type}s found nearby.")

        elif query_type == "Reverse Geocode":
            # Nominatim reverse geocoding
            url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={lat}&lon={lon}"
            headers = {'User-Agent': 'StreamlitOSMExplorer/1.0'}
            response = requests.get(url, headers=headers, timeout=10)
            data = response.json()

            if 'display_name' in data:
                st.success("Location found!")
                st.write(f"**Address:** {data['display_name']}")
                st.json(data['address'])
            else:
                st.warning("No location data found.")

    except Exception as e:
        st.error(f"Error querying OSM: {str(e)}")

# Footer
st.divider()
st.markdown("""
### About This App
This Streamlit application demonstrates the capabilities of OpenStreetMap integration with various interactive features:
- Multiple map tile layers and styles
- Interactive markers and circles
- Drawing and measurement tools
- Heatmap visualization
- Real-time OSM data queries via Overpass API
- Reverse geocoding with Nominatim

**Data Source:** [OpenStreetMap](https://www.openstreetmap.org) © OpenStreetMap contributors
""")
