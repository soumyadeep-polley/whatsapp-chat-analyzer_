from urlextract import URLExtract
extract = URLExtract()
from wordcloud import WordCloud
import pandas as pd
from collections import Counter
import emoji


def fetch_stats (selected_user,df):

    if selected_user != "Overall":
        df = df[df['users'] == selected_user]
    #1fetch the total no.of message
    num_messages = df.shape[0]

    #2Total no.of words
    words = []
    for message in df['messages']:
        words.extend(message.split())

    #3Total no.of media
    num_media_messages = df[df['messages'] == '<Media omitted>\n'].shape[0]

    #4Total no.of link shared
    links = []
    for message in df['messages']:
        links.extend(extract.find_urls(message))

    return num_messages, len(words), num_media_messages , len(links)

def most_busy_users(df):

    #1. bar charts
    x= df[df['users']!= "Group Notification"]['users'].value_counts().head()

    #2. % of message
    temp = df[df['users'] != "Group Notification"]
    df= round((temp['users'].value_counts()/len(temp)*100),2).reset_index().rename(columns={'index':'Names','users':'percent'})

    return x,df

#word cloud function
def create_word_cloud(selected_user,df):
     if selected_user != "Overall":
        df = df[df['users'] == selected_user]

     wc = WordCloud(width=500,height=500,min_font_size=10,background_color='white')
     df_wc = wc.generate(df['messages'].str.cat(sep=" "))
     return df_wc


#most common words
def most_common_words(selected_user, df):
    if selected_user != "Overall":
        df = df[df['users'] == selected_user]

    temp = df[df['users']!="Group Notification"]
    temp = temp[temp['messages'] != "<Media omitted>\n"]

    words = []
    for message in temp['messages']:
        words.extend(message.split())

    word_counts = Counter(words)
    most = pd.DataFrame(word_counts.most_common(20),columns=['word','count'])
    return most


def emoji_helper (selected_user,df):
    if selected_user != "Overall":
        df = df[df['users'] == selected_user]

    emojis=[]
    for message in df['messages']:
        emojis.extend([c for c in message if c in emoji.EMOJI_DATA])

    emojis_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))),columns=['emoji', 'count'])
    return emojis_df

def monthly_timeline(selected_user,df):
    if selected_user != "Overall":
        df= df[df['users'] == selected_user]

    timeline = df.groupby(['year','month_num','month']).count()['messages'].reset_index()

    time = []
    for i in range (timeline.shape[0]):
        time.append(timeline['month'][i] + "-" + str(timeline['year'][i]))

    timeline['time'] = time

    return timeline

def daily_timeline(selected_user,df):
    if selected_user != "Overall":
        df= df[df['users'] == selected_user]

    d_timeline = df.groupby(['only_date']).count()['messages'].reset_index()
    return d_timeline

def week_activity(selected_user,df):
    if selected_user != "Overall":
        df= df[df['users'] == selected_user]

    return df['day_name'].value_counts()

def month_activity(selected_user,df):
    if selected_user != "Overall":
        df= df[df['users'] == selected_user]

    return df['month'].value_counts()

def activity_heatmap(selected_user,df):
    if selected_user != "Overall":
        df= df[df['users'] == selected_user]

    activity = df.pivot_table(index='day_name',columns='period',values='messages',aggfunc='count').fillna(0)
    return activity