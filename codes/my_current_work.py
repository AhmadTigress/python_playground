#from google.colab import drive
#drive.mount("/content/drive")

import plotly.express as px
import pandas as pd

file_path = "/content/drive/My Drive/Data Science/new.json"

#Load into pandas DataFrame
population_data = pd.read_json(file_path)
#print(loaded_file)

# Sort the population data
sort_population_data = population_data.sort_values(by="country")
print(sort_population_data)    

""""""""""""""""""""""""
gg
""""""""""""""""""""""""
import plotly.express as px
import pandas as pd

# Load the JSON data into a pandas DataFrame
file_path = "/content/drive/My Drive/Data Science/new.json"
population_data = pd.read_json(file_path)

# Create a choropleth map using plotly express
fig = px.choropleth(
    population_data,
    locations="cca3",  # You can use cca2 or cca3 depending on your data
    color="pop2023",  # Column representing the population
    hover_name="country",  # Column to display country name on hover
    color_continuous_scale="Viridis",  # You can choose other color scales like "Blues", "Cividis", etc.
    projection="natural earth",  # Projection type for the map
    title="World Population by Country in 2023"
)

# Show the plot
fig.show()


""""""""""""""""""""""
ggg
""""""""""""""""""""""
fig = px.choropleth(
    df,
    locations="cca3",
    color="population",
    hover_name="country",
    title="Interactive Map Example"
)

# Adding interactive buttons (example: toggle between log scale and normal)
fig.update_layout(
    updatemenus=[
        dict(
            buttons=[
                dict(label="Linear Scale",
                     method="relayout",
                     args=[{"coloraxis.colorscale": "Viridis"}]),
                dict(label="Log Scale",
                     method="relayout",
                     args=[{"coloraxis.colorscale": "Viridis", "coloraxis.cmin": 1}])
            ],
            direction="down"
        )
    ]
)

fig.show()

