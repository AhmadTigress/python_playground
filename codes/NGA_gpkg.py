file = gpd.read_file("/content/drive/My Drive/Data Science/NGA.gpkg")

# Check 1st row
#print(file.head())

# Inspect each ;ADM_ADM_1 or ADM_ADM_2
# ADM_1 = adm_one
adm_one = gpd.read_file("/content/drive/My Drive/Data Science/NGA.gpkg", layer="ADM_ADM_1")
adm_two = gpd.read_file("/content/drive/My Drive/Data Science/NGA.gpkg", layer="ADM_ADM_2")

print(adm_one)
print(adm_two)

kogi_state = adm_one[adm_one['NAME_1' == 'Kogi']]
kogi_state.plot()