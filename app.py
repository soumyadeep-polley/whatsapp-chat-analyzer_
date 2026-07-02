import streamlit as st
from matplotlib.pyplot import xticks
import seaborn as sns
import preprocessor,helper
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.dates as mdates
import numpy as np



st.sidebar.title("Whatsapp Chat Analyser")

uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8", errors="ignore")
    df=preprocessor.preprocess(data)
    st.dataframe(df)


    #fetch unique users
    user_list = df['users'].unique().tolist()
    user_list.remove('Group Notification')
    user_list.sort()
    user_list.insert(0,"Overall")

    selected_user = st.sidebar.selectbox("Show analysis wrt",user_list)

    if st.sidebar.button("Show Analysis"):
        st.title("Top Statistics")
        num_messages , words , num_media_messages, num_links = helper.fetch_stats(selected_user,df)

        col1,col2,col3,col4 = st.columns(4)

        with col1:
            st.header('Total Messages')
            st.title(num_messages)
        with col2:
            st.header("Total Words")
            st.title(words)
        with col3:
            st.header("Media Shared")
            st.title(num_media_messages)
        with col4:
            st.header("Links Shared")
            st.title(num_links)



        #monthly timeline
        st.title("Monthly Timeline")
        timeline = helper.monthly_timeline(selected_user,df)
        fig, ax = plt.subplots()
        ax.plot(timeline['time'],timeline['messages'],color='red')
        plt.xticks(rotation=90)
        plt.xticks(timeline['time'][::3])
        st.pyplot(fig)


        #daily timeline
        st.title("Daily Timeline")
        d_timeline = helper.daily_timeline(selected_user,df)
        d_timeline['only_date'] = pd.to_datetime(d_timeline['only_date'])
        fig, ax = plt.subplots(figsize=(12, 5))
        ax.plot(d_timeline['only_date'], d_timeline['messages'],color = "purple")
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b %Y'))
        fig.autofmt_xdate()
        plt.tight_layout()
        st.pyplot(fig)



        #actitivity map
        st.title('Activity Map')
        col1,col2 = st.columns(2)
        with col1:
            st.header("Most busy day")
            busy_day = helper.week_activity(selected_user,df)
            fig,ax = plt.subplots()
            ax.pie(busy_day.values, labels=busy_day.index, autopct="%0.2f%%")
            st.pyplot(fig)

        with col2:
            st.header("Most busy month")
            busy_month = helper.month_activity(selected_user, df)
            fig, ax = plt.subplots()
            ax.bar(busy_month.index, busy_month.values,color='orange')
            xticks(rotation = 90)
            st.pyplot(fig)


        st.title("Weakly Activity Map")
        activity = helper.activity_heatmap(selected_user,df)
        fig , ax = plt.subplots()
        ax = sns.heatmap(activity)
        st.pyplot(fig)


        #finding the busiest users in the group (Group level)
        if selected_user == "Overall":
            st.title("Most Busy Users")
            x,new_df= helper.most_busy_users(df)
            fig , ax = plt.subplots()

            col1,col2 = st.columns(2)
            with col1:
                ax.bar(x.index,x.values)
                plt.xticks(rotation=45)
                st.pyplot(fig)

            with col2:
                st.dataframe(new_df)

        #Word cloud
        st.title("Word Cloud")
        df_wc = helper.create_word_cloud(selected_user,df)
        fig , ax = plt.subplots()
        ax.imshow(df_wc)
        st.pyplot(fig)

        #Most common word
        st.title("Most Common Words")
        most_common_df = helper.most_common_words(selected_user,df)
        fig , ax = plt.subplots()
        colors = plt.cm.coolwarm(np.linspace(0, 1, len(most_common_df['word'])))
        ax.barh(most_common_df['word'],most_common_df['count'],color=colors)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        st.pyplot(fig)

        #Emoji df
        st.title("Emoji Analysis")
        emoji_df=helper.emoji_helper(selected_user,df)

        col1,col2 = st.columns(2)
        with col1:
            st.dataframe(emoji_df)
        with col2:
            fig, ax = plt.subplots()
            ax.bar(emoji_df['emoji'], emoji_df['count'],color='green')
            st.pyplot(fig)






