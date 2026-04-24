import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("E:/python/str/UCI_Credit_Card.csv", sep=';')

mapping = {
    1: 'Муж',
    2: 'Жен'
}

map_education = {
    1: 'Школа',
    2: 'Универ',
    3: 'Магистр',
    0: 'Other',
    5: 'Other',
    6: 'Other'
}
#=================================

# replace (работает и с Series, и с DataFrame)
df['EDUCATION'] = df['EDUCATION'].replace(map_education)
#=================================
# NaN, если есть, тоже в 'Other'
df['EDUCATION'] = df['EDUCATION'].fillna('Other')
df.rename(columns={'default.payment.next.month': 'default'}, inplace=True)
# Смотрим распределение ПОСЛЕ создания текстовой колонки
#print("\nТекстовая колонка EDUCATION:")
#print(df['EDUCATION'].value_counts(dropna=False))
#=================================
# Принудительно переводим строки в числа (нечисловые значения станут NaN)
#df['LIMIT_BAL'] = pd.to_numeric(df['LIMIT_BAL'], errors='coerce')
#df['IS_HIGH_RISK'] = ((df['LIMIT_BAL'] < 50000) & (df['AGE'] < 25)).astype(int)
#print(df[['LIMIT_BAL', 'AGE', 'IS_HIGH_RISK']])
bins = [0, 24, 35, 50, 200]          # левая граница не включается, кроме первой
labels = ['<25', '25-35', '35-50', '50+']
#=================================
# 2. Создаём новую колонку
df['AGE_GROUP'] = pd.cut(df['AGE'], bins=bins, labels=labels, right=True)
print(df[['AGE', 'AGE_GROUP']])
#=================================
# 1. Вычесляем дефолт 
# 0 - нет дефолта, 1 - дефолт
# Развернутая таблица (как Excel)
print("="*50)
print("ТА ЖЕ ТАБЛИЦА, НО В УДОБНОМ ФОРМАТЕ")
print("="*50)
pivot_table = df.groupby('default')['AGE_GROUP'].size()
pivot_table.columns = ['Платит (0)', 'Дефолт (1)']
print(pivot_table)
print("\n")
#=================================
# Медианный кредитный лимит
print("="*50)
print("МЕДИАННЫЙ КРЕДИТНЫЙ ЛИМИТ")
print("="*50)
df['LIMIT_BAL'] = pd.to_numeric(df['LIMIT_BAL'], errors='coerce')
median_limit = df.groupby('default')['LIMIT_BAL'].median()
print(f"НЕ дефолтеры: {median_limit[0]:,.0f} NT$")
print(f"Дефолтеры:    {median_limit[1]:,.0f} NT$")
print(f"Разница:      {median_limit[0] - median_limit[1]:,.0f} NT$")
print("\n")
#Вывод: Медийный кредитный лимит у дефолтеров меньше примерно на 40%, чем у не дефолтеров.

#2.  **Платежная дисциплина (Главная фишка для Т-Банка):**
#    Возьми колонку `PAY_0` (Статус платежа в прошлом месяце).
#    Посчитай простую метрику: **Доля дефолта внутри каждой категории статуса**.
print("="*50)
print("Статус платежа в прошлом месяце")
print("="*50)
#Решение 
mean_group_defualt_PAY_0 = df.groupby('PAY_0')['default'].mean() * 100
#Сделать проценты
print(mean_group_defualt_PAY_0)

df_sample = df.sample(n=50, random_state=42)  # random_state для воспроизводимости

x = df_sample['AGE']
y = pd.to_numeric(df_sample['BILL_AMT1'])
colors = ['green' if x == 0 else 'red' for x in df_sample['default']]

plt.scatter(x, y, alpha=0.7, edgecolors='black',  c=colors, s=15)
plt.title("Связь возраста и суммы счета")
plt.xlabel("Возраст")
plt.ylabel("Сумма счета")
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()
#Ответ
#Этот график говорит тебе, что простая зависимость "Чем старше, тем больше платит" или "Чем больше долг, тем выше риск невозврата" здесь не работает однозначно.
#Огромные долги часто обслуживаются нормально (зеленые точки вверху).
#Дефолты случаются и при маленьких, и при средних суммах.


