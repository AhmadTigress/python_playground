
import plotly.express as px
import pandas as pd

# Sample population data
data = {
    'country': ['Cyprus', 'Czech Republic', 'DR Congo', 'Denmark'],
    'iso_alpha': ['CY', 'CZ', 'CD', 'DK'],
    'pop2022': [1251488, 10493986, 99010212, 5882261]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Create a choropleth map
fig = px.choropleth(df, locations="iso_alpha",
                    color="pop2022",  # Data to represent
                    hover_name="country",  # Country names on hover
                    color_continuous_scale=px.colors.sequential.Plasma,
                    title="World Population in 2022 by Country")

# Show the map
fig.show()
""""""""""""""""""""""""""""""""""""""""""""""""""""""

# Enhanced world population 1

import plotly.express as px
import pandas as pd

# Sample population data
data = {
    'country': ['Cyprus', 'Czech Republic', 'DR Congo', 'Denmark'],
    'iso_alpha': ['CY', 'CZ', 'CD', 'DK'],
    'pop2022': [1251488, 10493986, 99010212, 5882261],
    'density': [139.2, 136.5, 37.6, 137.9]  # Example additional data (population density)
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Create a choropleth map with additional customizations
fig = px.choropleth(df, 
                    locations="iso_alpha",
                    color="pop2022",  # Data to represent with color
                    hover_name="country",  # Country names on hover
                    hover_data=["density"],  # Additional hover info (like density)
                    color_continuous_scale=px.colors.sequential.Plasma,
                    title="World Population in 2022 by Country",
                    labels={'pop2022': 'Population', 'density': 'Population Density (/km²)'})  # Custom labels

# Update layout for the color bar and title font
fig.update_layout(
    geo=dict(projection_type='natural earth'),  # Change map projection
    coloraxis_colorbar=dict(
        title="Population",  # Title for the color bar
        tickvals=[1e6, 5e7, 1e8],  # Example tick values
        ticktext=["1M", "50M", "100M"]  # Tick labels
    ),
    title_font_size=20,  # Title font size
    font=dict(family="Arial", size=14, color="black"),  # Customize font
    geo_bgcolor='lightblue'  # Change map background color
)

# Show the map
fig.show()
