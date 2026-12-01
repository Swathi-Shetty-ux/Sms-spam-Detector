#!/usr/bin/env python
# coding: utf-8

# In[18]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# In[19]:


sns.set_style("whitegrid")


# In[20]:


import pandas as pd

df = pd.read_csv("C:\\Users\\Dell\\Downloads\\p19.csv", encoding='latin1')

df.head()


# In[21]:


df.shape


# In[22]:


df.info


# In[27]:


df=df[['v1','v2']]
df['length']=df['v2'].apply(len)
sns.boxplot(x='v1',y='length',data=df)
plt.title('box plot of sms data')
plt.xlabel('Message type')
plt.ylabel('Message length')
plt.show()


# In[32]:


df['length']=df['v2'].apply(len)
sns.histplot(df['length'],bins=30)
plt.title('Histogram of sms data')
plt.xlabel('Message type')
plt.ylabel('Message length')
plt.show()


# df.describe()

# In[17]:


print(df.columns)


# In[ ]:





# In[ ]:





# 
