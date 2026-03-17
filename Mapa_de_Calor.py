import plotly.express as px
import plotly.io as pio
from base_dados import Base_Dados

pio.renderers.default = "browser"

fig = px.density_map(
    Base_Dados,
    lat='Lat',
    lon='Log',
    z='Entregas',
    radius=30,
    center=dict(lat=-29.25, lon=-51.10),
    zoom=7,
    map_style='open-street-map'
)

fig.show()
fig.write_html("mapa_calor.html")