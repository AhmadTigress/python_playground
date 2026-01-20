"""
Range of Colors If the data has a wide range of values, 
you can limit or normalize the color scale
"""
fig = px.choropleth(
    sort_population_data,
    locations="cca3"
    color="pop2022"
    hover_name="country"
    title="World Population, 2022"
    projection="orthographic"  # 'natural earth' or 'mercator'
    color_continuous_scale='Cividis'  # 'Viridis' or 'Blues' or 'Reds'
    range_color=(0, 15000000)   # Set the range of color scale
)

fig.show()