fig.update_layout(
    updatemenus=[
        dict(
            type="buttons",
            buttons=[
                dict(label="Viridis Scale",
                    method="relayout",
                    args=[{"coloraxis.colorscale": "Viridis"}]
                ),
                dict(label="Cividis Scale",
                    method="relayout",
                    args=[{"coloraxis.colorscale": "Cividis"}]
                )
            ]
        )
    ]
)

fig.update_layout()  # funtion for interaction
updatemenus[]  # It is a list of dictionary; where each dictionary represents a set of buttons or control
 # in this example, we have only one dictionary in the updatemenus[]
 # the dict(type="buttons", buttons=[])
 
dict(type="buttons", buttons=[]) 
  # It defines a set of buttons and their behaviour
  
buttons=[] 
# This is a list of buttons that will appear in the menu.
# each button is represented by a dictionary that defines 
#...what the button performs when clicked