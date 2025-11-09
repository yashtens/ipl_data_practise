import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

data=pd.read_csv('dataset/data.csv')
match=pd.read_csv('dataset/match.csv')
data=data.merge(match,left_on='match_id',right_on='id')
team1=data['team1'].unique().tolist()
team2=data['team2'].unique().tolist()

#--------------------------------------------------------------------------------------------------------------------------
winner=pd.DataFrame({
'Ipl_season':[2008,2009,2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021],
'winner':['Rajasthan Royals','Deccan Chargers','Chennai Super Kings','Chennai Super Kings','Kolkata Knight Riders','Mumbai Indians','Kolkata Knight Riders','Mumbai Indians','Sunrisers Hyderabad',
         'Mumbai Indians','Chennai Super Kings','Mumbai Indians','Mumbai Indians','Chennai Super Kings']
})

#--------------------------------------------------------------------------------------------------------------------------
st.header('Ipl Records of the Team Till 2008 and 2017:')
st.sidebar.header('Indian Criket Matches')
st.sidebar.subheader('Select the Ipl Team:')
s1=st.sidebar.selectbox('Team1',team1)
s2=st.sidebar.selectbox('Team2',team2)
s3=st.sidebar.selectbox('Tropy winner of the Season',set(match['season'].tolist()))
btn3=st.sidebar.button('Get_the_winner')

if s1 and s2:
    st.title(s1+'  Vs  '+s2)
    col1, col2 = st.columns(2)
    with col1:
        st.subheader('Top run scorer:')
        record = data[(data['batting_team'] == s1) & (data['bowling_team'] == s2)]
        top_10_batsman = record.groupby('batsman')['batsman_runs'].sum().sort_values(ascending=False).head(5)
        top_10_batsman = top_10_batsman.reset_index()
        st.dataframe(top_10_batsman)
    with col2:
        st.subheader('Top Wiket Taker:')
        bowler = record[record['dismissal_kind'].isin(['bowled', 'caught', 'caught and bowled', 'hit wicket', 'lbw', 'stumped'])]
        bolwer = bowler.groupby('bowler')['dismissal_kind'].count().sort_values(ascending=False).head(5)
        bolwer = bolwer.reset_index()
        st.dataframe(bolwer)

    st.header('Match records:')
    s=st.number_input('Enter the Season:',format='%d')
    btn=st.button('Get_records')
    if btn:
        match=match[(match['team1'] == s1) & (match['team2'] == s2)]
        match_records=match[['season','team1','team2','toss_winner','winner','win_by_runs','venue','player_of_match']]
        season_record = match_records[match_records['season'] == s]
        st.dataframe(season_record,width=1000)
#------------------------------------------------------------------------------------------------------------------------------------
#season data
if btn3:
    if s3:
        a=winner[winner['Ipl_season'] == s3]
        st.dataframe(a,width=1000)
        if s3 == 2008:
            st.image('asset/rajastan_royal.jpg',width=1000)
            st.text('Rajasthan Royal are the Campian')
            st.balloons()
        elif s3==2016:
            st.image('asset/srh.webp ',width=1000)
            st.text('Sunrisers Hyderabad are the Campian')
            st.balloons()
        elif s3 == 2009:
            st.image('asset/2008.jpg',width=1000)
            st.text('Deccan Charges are the Campian')
            st.balloons()
        elif s3 == 2010:
            st.image('asset/csk', width=1000)
            st.text('Chennai Super Kings are the Campian')
            st.balloons()

        elif s3 == 2011:
            st.image('asset/csk', width=1000)
            st.text('Chennai Super Kings are the Campian')
            st.balloons()
        elif s3 == 2012:
            st.image('asset/kkr.jpg', width=1000)
            st.text('Kolkta Knight Rider are the Campian')
            st.balloons()

        elif s3 == 2013:
            st.image('asset/mumbai_indian.jpg', width=1000)
            st.text('Mumbai Indian are the Campian')
            st.balloons()

        elif s3 == 2014:
            st.image('asset/kkr.jpg', width=1000)
            st.text('Kolkta Knight Rider are the Campian')
            st.balloons()

        elif s3 == 2015:
            st.image('asset/mumbai_indian.jpg', width=1000)
            st.text('Mumbai Indian are the Campian')
            st.balloons()

        elif s3 == 2017:
            st.image('asset/mumbai_indian.jpg', width=1000)
            st.text('Mumbai Indian are the Campian')
            st.balloons()
        elif s3 == 2018:
            st.image('asset/csk', width=1000)
            st.text('Chennai Super Kings are the Campian')
            st.balloons()

        elif s3 == 2019:
            st.image('mumbai_indian.jpg', width=1000)
            st.text('Mumbai Indian are the Campian')
            st.balloons()
        elif s3 == 2020:
            st.image('asset/mumbai_indian.jpg', width=1000)
            st.text('Mumbai Indian are the Campian')
            st.balloons()
        elif s3 == 2021:
            st.image('asset/csk', width=1000)
            st.text('Chennai Super Kings are the Campian')
            st.balloons()