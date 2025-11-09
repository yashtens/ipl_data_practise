import pandas as pd
import numpy as np
import  dash
import plotly.graph_objects as go
import dash_html_components as html
from dash import dcc

data=pd.read_csv('dataset/gapminder_data_graphs.csv')
app=dash.Dash()
app.layout=html.Div([
    html.Div(children=[html.H1('My first Dashboard:',style={'color':'red','text-align':'center'})],style={'border':'1px solid black','padding':'5px','float':'left','width':'100%','height':'50px'}),
    html.Div(children=[dcc.Graph(id='scatter-plot',
                       figure={'data':[go.Scatter(x=data['life_exp'],y=data['services'],mode='markers')],
                               'layout':go.Layout(title='Scatter Plot',xaxis={'title':'Life Expectancy'},yaxis={'title':'Services'})})]
                      ,style={'border':'1px solid black','padding':'5px','float':'left','width':'49%','height':'500px'}),
    html.Div(children=[dcc.Graph(id='pie-plot',
                                 figure={
                                     'data':[go.Pie(labels=data['life_exp'],values=data['services'])],
                                     'layout':go.Layout(title='pie chart')
                                 })],style={'border':'1px solid black','padding':'5px','float':'left','width':'49%','height':'500px'})
])
if __name__=='__main__':
    app.run()
