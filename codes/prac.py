fig.update_layout(updatemenus=[dict(type="buttons",bottons[dict(),dict()])])

fig.update_layout(
    updatemenus=[
        dict(type="buttons",
            bottons[
               dict(label="Viridis Scale"
                    method="relayout"
                    args=[{"coloraxis.colorscale": "Viridis"}]
               ),
               dict(label="Reds Scale"
                    method="relayout"
                    args=[{"coloraxis.colorscale": "Reds"}]
                    
               )
            ]
            
        )
    ]
)