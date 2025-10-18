import streamlit as st
import pandas as pd
import preprocessor,helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff


df = pd.read_csv('athlete_events.csv')
region_df=pd.read_csv('noc_regions.csv')

df = preprocessor.preprocess(df,region_df)

st.sidebar.title('Olympics Analysis ')

st.sidebar.image('https://akm-img-a-in.tosshub.com/indiatoday/images/story/202306/olympic_pic-sixteen_nine.jpg?VersionId=.tTgoRg10HOP3Jd9wr090TQFZ7pkUvmR&size=690:388')

user_menu=st.sidebar.radio(
    'Select an Option',
    ('Medal Tally','Overall Analysis','Country-wise-Analysis','Athlete-wise Analysis')
)

st.dataframe(df)

st.sidebar.title('Olympics Analysis')

if user_menu =='Medal Tally':
    st.sidebar.header('Medal Tally')
    years,country = helper.country_year_list(df)
    selected_year = st.sidebar.selectbox('Select Year',years)
    selected_country = st.sidebar.selectbox('Select Country',country)


    medal_tally = helper.fetch_medal_tally(df,selected_year,selected_country)
    if selected_year=='Overall' and selected_country =='Overall':
        st.title('Overall Tally')
    if selected_year!='Overall' and selected_country =='Overall':
        st.title('Medal Tally in '+ str(selected_year)+ 'Olympics')
    if selected_year=='Overall' and selected_country !='Overall':
        st.title(selected_country+ ' Overall Performance')
    if selected_year!='Overall' and selected_country !='Overall':
        st.title(selected_country + ' Performance in '+ str(selected_year) + " Olympics")
    #st.dataframe(medal_tally)
    st.table(medal_tally)

if user_menu == 'Overall Analysis':

    if user_menu == 'Overall Analysis':
        editions = df['Year'].unique().shape[0] - 7
        cities = df['City'].unique().shape[0]
        sports = df['Sport'].unique().shape[0]
        events = df['Event'].unique().shape[0]
        athletes = df['Name'].unique().shape[0]
        nations = df['region'].unique().shape[0]

        st.title('Top Statistics')
        col1, col2, col3 = st.columns(3)
        with col1:
            st.header('Editions')
            st.title(editions)

        with col2:
            st.header('Hosts')
            st.title(cities)

        with col3:
            st.header('Sports')
            st.title(sports)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.header('Events')
            st.title(events)

        with col2:
            st.header('Athletes')
            st.title(athletes)

        with col3:
            st.header('Nations')
            st.title(nations)

        st.title('Participating Nations Over Time')

        nations_over_time = df.drop_duplicates(['Year', 'region'])['Year'].value_counts().reset_index()
        nations_over_time = nations_over_time.sort_values('Year')
        nations_over_time.rename(columns={'Year': 'Edition', 'count': 'No of Countries'}, inplace=True)

        st.write("DEBUGGING: DataFrame sent to plot:")
        st.dataframe(nations_over_time)

        fig = px.line(nations_over_time, x='Edition', y='No of Countries')
        st.plotly_chart(fig)
        st.title('Athletes Over Time')

        athletes_over_time = df.drop_duplicates(['Year', 'Name'])['Year'].value_counts().reset_index()
        athletes_over_time = athletes_over_time.sort_values('Year')
        athletes_over_time.rename(columns={'Year': 'Edition', 'count': 'No of Athletes'}, inplace=True)

        fig2 = px.line(athletes_over_time, x='Edition', y='No of Athletes')
        st.plotly_chart(fig2)

        st.title('No of over time(Every Sport)')
        fig,ax = plt.subplots(figsize=(25,25))
        x = df.drop_duplicates(['Year', 'Sport', 'Event'])
        ax = sns.heatmap(x.pivot_table(index='Sport', columns='Year',values='Event',aggfunc='count').fillna(0).astype('int'),annot=True)

        st.pyplot(fig)

        st.title("Most Successful Athletes")
        sport_list = df['Sport'].unique().tolist()
        sport_list.sort()
        sport_list.insert(0,'Overall')

        selected_sport = st.selectbox('Select a sport', sport_list)
        x = helper.most_successful(df,selected_sport)
        st.table(x)


if user_menu == 'Country-wise-Analysis':
    st.sidebar.title('Country-wise Analysis')

    country_list = df['region'].dropna().unique().tolist()
    country_list.sort()
    selected_country = st.sidebar.selectbox('Select a Country', country_list)

    country_df = helper.yearwise_medal_tally(df, selected_country)

    st.title(f"{selected_country}'s Medal Tally over the Years")
    if not country_df.empty:
        import plotly.express as px

        fig3 = px.line(country_df, x='Year', y='Medal')
        st.plotly_chart(fig3)
    else:
        st.write(f"No medal data found for {selected_country}")



    st.title(selected_country + ' excels in the following Sports')
    pt = helper.country_event_heatmap(df,selected_country)
    fig,ax = plt.subplots(figsize=(20,20))
    ax = sns.heatmap(pt,annot=True)
    st.pyplot(fig)

    st.title('Top 10 athletes of ' + selected_country)

    top10_df = helper.most_successful_countrywise(df,selected_country)
    st.table(top10_df)

if user_menu == 'Athlete-wise Analysis':
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])

    x1 = athlete_df['Age'].dropna()
    x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna()
    x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna()
    x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna()

    fig = ff.create_distplot([x1, x2, x3, x4], ['Overall Age', 'Gold Medalist', 'Silver Medalist', 'Bronze Medalist'],show_hist=False, show_rug=False)

    st.plotly_chart(fig)

    x = []
    name = []
    famous_sport= ["Aeronautics", "Alpine Skiing", "Alpinism", "Archery",
                             "Art Competitions", "Athletics", "Badminton", "Baseball",
                             "Basketball", "Basque Pelota", "Beach Volleyball",
                             "Biathlon", "Bobsleigh", "Boxing", "Canoeing", "Cricket",
                             "Croquet", "Cross Country Skiing", "Curling", "Cycling",
                             "Diving", "Equestrianism", "Fencing", "Figure Skating",
                             "Football", "Golf", "Gymnastics", "Handball", "Hockey",
                             "Ice Hockey", "Je Juitsu", "Jeu De Paume", "Judo",
                             "Lacrosse", "Luge", "Military Ski Patrol",
                             "Modern Pentathlon", "Motorboating", "Polo", "Racquets",
                             "Rhythmic Gymnastics", "Roque", "Rowing", "Rugby", "Rugby Sevens",
                             "Sailing", "Shooting", "Short Track Speed Skating", "Skeleton",
                             "Ski Jumping", "Snowboarding", "Softball", "Speed Skating",
                             "Surfing", "Swimming", "Synchronized Swimming", "Table Tennis"]


    for sport in famous_sport:
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        x.append(temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna())
        name.append(sport)

    fig = ff.create_distplot([athlete_df['Age'].dropna()], ['Age Distribution'])
    fig.update_layout(autosize=False, width=1000, height = 600)
    st.title('Distribution of Age wrt Sports(Gold Medalist)')
    st.plotly_chart(fig)














