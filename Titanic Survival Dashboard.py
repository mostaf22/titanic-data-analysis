#!/usr/bin/env python
# coding: utf-8

# ## 4. التحليل الاستكشافي للبيانات (EDA) - الإجابة على أسئلتنا
# 
# 
# (Now that the data is clean and features are engineered, we will turn our analysis into visualizations. We will focus on answering the following KPIs to understand the "story" of survival:)
# 
#  (KPIs) 
# 1.  **Survival Rate by Gender**
# 2.  **Survival Rate by Passenger Class (Pclass)**
# 3.  **Survival Rate by Class and Gender** (The core relationship)
# 4.  **Survival Rate by Age Group**
# 5.  **Survival Rate by Fare (Ticket Price)**
# 6.  **Survival Rate by Deck (Cabin Location)** (From our feature engineering)
# 7.  **Survival Rate by Family Size** (From our feature engineering)
# 8.  **Survival Rate by Embarkation Port**
# 
# ---

# # Import Libraries

# In[19]:


pip install pandas


# In[20]:


import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns
import warnings ## used to ignore warnings
warnings.filterwarnings('ignore')
get_ipython().run_line_magic('matplotlib', 'inline')


# # Load the Dataset
# 

# In[21]:


df= pd.read_csv('Titanic-Dataset.csv', encoding='cp1256')


# In[22]:


df


# In[23]:


print("Shape:", df.shape)
display(df.head())


# # Explore the Data
# 

# In[24]:


display(df.info())


# In[25]:


display(df.describe())


# In[26]:


print("\nMissing values per column:")
display(df.isnull().sum())


# In[27]:


# Remove duplicates if any
df.drop_duplicates(inplace=True)
df 


# # Data Cleaning
# 

# In[32]:


median_age_by_group = df.groupby(['Pclass', 'Sex'])['Age'].transform('median')

df['Age'] = df['Age'].fillna(median_age_by_group)


# In[33]:


display(df.isnull().sum())


# In[37]:


# (السطور دي المفروض اشتغلت تمام عندك)
most_frequent_port = df['Embarked'].mode()[0]
df['Embarked'] = df['Embarked'].fillna(most_frequent_port)



# In[38]:


display(df.isnull().sum())


# In[39]:


# مش هنعمل تنظيف للعمود ده، لكن خلينا نحذف عمود 'deck' اللي seaborn ضافته عشان ميعملش لخبطة
if 'deck' in df.columns:
    df = df.drop('deck', axis=1)


# In[40]:


display(df.isnull().sum())

1. استخراج أول حرف من عمود 'Cabin'
 .str[0] بتجيب أول حرف. لو القيمة (NaN) هتفضل (NaN)
 لاحظ استخدام .astype(str) كاحتياط لو فيه أرقام في عمود الكابينة

 2. المشكلة: أي حد كان (NaN) هيتحول لأول حرف من "nan" وهو 'n'
    إحنا عاوزين نحول الـ 'n' دي لـ 'U' (اختصار Unknown)
    (ده تعديل مهم عن خطة الإكسيل، لأن بايثون بيتعامل مع NaN كـ str بشكل مختلف)
   (تعديل آخر): الطريقة الأفضل هي ملء الـ NaN في `Cabin` الأول بقيمة وهمية

# In[44]:


df['Deck'] = df['Cabin'].astype(str).str[0]
df['Deck'] = df['Cabin'].str[0] 
df['Deck'] = df['Deck'].fillna('U') 


# In[47]:


print(df['Deck'].value_counts())


# In[46]:


display(df.isnull().sum())


# In[48]:


df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

# 2. (اختياري) اتأكد من النتيجة
print("\n----- توزيع أحجام العائلات -----")
print(df['FamilySize'].value_counts().sort_index())

 1. لو 'FamilySize' == 1، يبقى هو 'Alone'   هنفترض إن كلهم مش لوحدهم الأول

2. هنغير القيمة لـ 1 (يعني True) بس للناس اللي 'FamilySize' == 1

# In[50]:


df['IsAlone'] = 0
df.loc[df['FamilySize'] == 1, 'IsAlone'] = 1


# In[51]:


print(df['IsAlone'].value_counts())


# In[52]:


display(df.isnull().sum())


# # EDA & Visualization

# # Survival Rate by Gender (النجاة حسب الجنس)

# In[54]:


sns.barplot(data=df, x='Sex', y='Survived')
plt.title('Survival Rate by Gender')
plt.show() 


# # Survival Rate by Passenger Class (Pclass) (النجاة حسب درجة السفر)

# In[55]:


sns.barplot(data=df, x='Pclass', y='Survived')
plt.title('Survival Rate by Passenger Class (Pclass)')
plt.show()


# # Survival Rate by Class and Gender (النجاة حسب الجنس والدرجة)

# In[56]:


# hue='Sex' هو اللي بيعمل التقسيمة (زي ما حطيت Sex في خانة Columns)
sns.barplot(data=df, x='Pclass', y='Survived', hue='Sex')
plt.title('Survival Rate by Class and Gender')
plt.show()


# In[61]:


pivot_data = df.pivot_table(index='Pclass', columns='Sex', values='Survived', aggfunc='mean')
pivot_data


# In[58]:


sns.heatmap(pivot_data, annot=True, fmt='.0%', cmap='coolwarm')
plt.title('Survival Rate by Class and Gender (Heatmap)')
plt.show()


# # Survival Rate by Deck (Cabin Location) (النجاة حسب الدور)

# In[57]:


# هنرتبهم عشان نشوف الأدوار من A لـ U
sns.barplot(data=df, x='Deck', y='Survived', order=['A','B','C','D','E','F','G','T','U'])
plt.title('Survival Rate by Deck (Cabin Location)')
plt.show()


# # معدل النجاة حسب الفئات العمرية (Age Group)

# In[62]:


age_bins = [0, 12, 18, 30, 50, 80]
age_labels = ['Child (0-12)', 'Teen (13-18)', 'Young Adult (19-30)', 'Adult (31-50)', 'Elder (51-80)']

df['AgeGroup'] = pd.cut(df['Age'], bins=age_bins, labels=age_labels, right=True)
sns.barplot(data=df, x='AgeGroup', y='Survived')
plt.title('Survival Rate by Age Group')
plt.show()


# # KPI 6: معدل النجاة حسب سعر التذكرة (Fare)

# In[63]:


fare_labels = ['Cheapest 25%', 'Medium-Low 25%', 'Medium-High 25%', 'Most Expensive 25%']
df['FareGroup'] = pd.qcut(df['Fare'], q=4, labels=fare_labels)

sns.barplot(data=df, x='FareGroup', y='Survived')
plt.title('Survival Rate by Fare Group (Quantiles)')
plt.show()


# # معدل النجاة حسب حجم العائلة (Family Size)

# In[64]:


sns.barplot(data=df, x='FamilySize', y='Survived')
plt.title('Survival Rate by Family Size')
plt.show()


# In[65]:


df.to_csv("Superstore_Sales_cleaned.csv", index=False)
print("✅ Cleaned data saved as 'Superstore_Sales_cleaned.csv'")


# In[ ]:




