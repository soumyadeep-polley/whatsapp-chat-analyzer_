import pandas as pd
import re


def preprocess(data):
    # Step 1: clean text (important for AM/PM issue)
    data = data.replace('\u202f', ' ')

    # Step 2: regex pattern
    pattern = r'(\d{1,2}/\d{1,2}/\d{2,4}, \d{1,2}:\d{2}\s?(?:AM|PM)) - '

    # Step 3: split correctly
    parts = re.split(pattern, data)

    dates = parts[1::2]
    messages = parts[2::2]

    # Step 4: dataframe
    df = pd.DataFrame({
        'message_date': dates,
        'user_message': messages
    })

    # Step 5: datetime conversion
    df['message_date'] = pd.to_datetime(df['message_date'], format='mixed', dayfirst=True)
    df.rename(columns={'message_date': 'date'}, inplace=True)

    # Step 6: extract user & message
    users = []
    msgs = []

    for message in df['user_message']:
        entry = re.split(r'([\w\W]+?):\s', message)

        if entry[1:]:
            users.append(entry[1])
            msgs.append(entry[2])
        else:
            users.append('Group Notification')
            msgs.append(entry[0])

    df['users'] = users
    df['messages'] = msgs

    df.drop(columns=['user_message'], inplace=True)

    # Step 7: time features
    df['only_date']=df['date'].dt.date
    df['year'] = df['date'].dt.year
    df['month_num']= df['date'].dt.month
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute
    df['day_name']=df['date'].dt.day_name()


    period = []

    for hour in df['hour']:
        if hour == 23:
            period.append("11 - 12 PM")
        elif hour == 0:
            period.append("12 - 1 AM")
        elif hour < 12:
            period.append(f"{hour} - {hour + 1} AM")
        elif hour == 12:
            period.append("12 - 1 PM")
        else:
            period.append(f"{hour - 12} - {hour - 11} PM")

    df['period'] = period





    return df

