# OpenStreetMap Streamlit Explorer

An interactive Streamlit application for exploring OpenStreetMap features with a rich set of widgets and visualization tools.

## Features

- **Multiple Map Styles**: Choose from various tile layers including OpenStreetMap, Stamen (Terrain, Toner, Watercolor), and CartoDB variants
- **Interactive Widgets**:
  - Custom markers with popups
  - Radius circles with adjustable size
  - Heatmap visualization
  - Mini map navigation
  - Fullscreen mode
  - Drawing tools (polylines, polygons, circles, markers)
  - Measurement tools for distance and area
- **OpenStreetMap Data Queries**:
  - Search for nearby amenities (restaurants, cafes, hospitals, schools, etc.)
  - Reverse geocoding to get address information
  - Integration with Overpass API for real-time OSM data
- **Responsive Layout**: Wide layout with sidebar controls and dual-column display

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd openstreetmap-streamlit-explorer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit app:
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

## Configuration

Use the sidebar to configure:
- **Location**: Set latitude, longitude, and zoom level
- **Map Style**: Choose your preferred tile layer
- **Map Features**: Toggle various interactive features on/off
- **Query Tools**: Search for nearby amenities or reverse geocode locations

## Technologies

- **Streamlit**: Web application framework
- **Folium**: Python library for interactive maps
- **OpenStreetMap**: Map data and tiles
- **Overpass API**: Real-time OSM data queries
- **Nominatim**: Geocoding service

## License

This project uses OpenStreetMap data, which is © OpenStreetMap contributors and available under the Open Database License (ODbL).

## Contributing

Feel free to submit issues or pull requests to enhance the functionality of this explorer!
