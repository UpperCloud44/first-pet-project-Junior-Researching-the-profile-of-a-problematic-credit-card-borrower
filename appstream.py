import streamlit as st
import pandas as pd

#Название приложения
st.title("T-bank default")

@st.cache_data
def load_data():
    
    df = pd.read_csv("E:/python/str/UCI_Credit_Card.csv", sep=';')

    mapping = {
        1: 'Муж',
        2: 'Жен'
    }
    df['SEX_NAME'] = df['SEX'].map({1: 'Муж', 2: 'Жен'})
    map_education = {
        1: 'Школа',
        2: 'Универ',
        3: 'Магистр',
        0: 'Other',
        5: 'Other',
        6: 'Other'
    }

    # replace (работает и с Series, и с DataFrame)
    df['EDUCATION'] = df['EDUCATION'].replace(map_education)
    # NaN, если есть, тоже в 'Other'
    df['EDUCATION'] = df['EDUCATION'].fillna('Other')
    df.rename(columns={'default.payment.next.month': 'default'}, inplace=True)
    df['LIMIT_BAL'] = pd.to_numeric(df['LIMIT_BAL'], errors='coerce')
    bins = [0, 24, 35, 50, 200]          # левая граница не включается, кроме первой
    labels = ['<25', '25-35', '35-50', '50+']
    #=================================
    # 2. Создаём новую колонку
    df['AGE_GROUP'] = pd.cut(df['AGE'], bins=bins, labels=labels, right=True)
    return df

df = load_data()

#Сайдбар
st.sidebar.header("Фильры риск-менеджера")
age_choice = st.sidebar.slider("Возраст", 20, 70, (20, 70))
sex_choice = st.sidebar.radio("Пол", ["Все", "Муж", "Жен"])

# Фильтрация
filtered_df = df[(df['AGE'] >= age_choice[0]) & (df['AGE'] <= age_choice[1])]
if sex_choice != "Все":
    filtered_df = filtered_df[filtered_df['SEX_NAME']  == sex_choice]
    

# Метрики наверху
col1, col2, col3 = st.columns(3)
col1.metric("Всего клиентов в выборке", len(filtered_df))
col2.metric("Уровень дефолта", f"{filtered_df['default'].mean()*100:.1f}%")
col3.metric("Средний лимит", f"{filtered_df['LIMIT_BAL'].mean():,.0f}")

# Графики (два простых)
st.bar_chart(filtered_df.groupby('AGE_GROUP')['default'].mean())