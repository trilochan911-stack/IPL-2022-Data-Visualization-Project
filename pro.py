import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv('PROJECT IPL 2022/IPL.csv')
#print(df.head())

#print(df.shape)

#print(df.info())


# ---- Check the size of rows and columns of the dataset
'''

print(f"Number of rows = {df.shape[0]} \nNumber of columns = {df.shape[1]}")

'''


# ---- Now let's see how many columns have null values in total.
'''

result = df.isnull().sum()

print(result)

'''

# ---- 1.Which team won the most matches?
'''

count = df['match_winner'].value_counts()
sns.barplot(y = count.index, x = count.values,palette='rainbow',width=0.2)
plt.show()

'''



# ---- 2.Toss Decision Trends
'''

count = df['toss_decision'].value_counts()
sns.barplot(x=count.index, y = count.values, palette='rainbow')
plt.show()

'''



# ---- 3.Toss Winner vs Match Winner
'''

count = df[df['toss_winner'] == df['match_winner']]['match_id'].count()
percentage = (count * 100 ) / df.shape[0]

print(percentage)

'''



# ---- 4.How do teams win? (Runs vs Wickets)
'''

sns.countplot(df['won_by'])
plt.show()

'''



# ---- 10 Most "Player of the Match" Awards
'''

val = df['player_of_the_match'].value_counts().head(10)
sns.barplot(y=val.index, x = val.values, palette='rainbow')
plt.show()

'''



# ---- Top Scorers
'''

val = df.groupby('top_scorer')['highscore'].sum().sort_values(ascending=False).head(2)
#print(val.head(2))

sns.barplot(y = val.index, x = val.values)
plt.show()

'''



# ---- 10 Best Bowling Figures
'''

df['wtks'] = df['best_bowling_figure'].apply(lambda x : x.split('--')[0])
df['wtks'] = df['wtks'].astype(int)
top_bowlers = df.groupby('best_bowling')['wtks'].sum().sort_values(ascending=False).head(10)

sns.barplot(y = top_bowlers.index, x = top_bowlers.values, palette='rainbow')
plt.show()

'''



# ---- Most Matches Played by Venue
'''

count = df['venue'].value_counts()
sns.barplot(y = count.index, x = count.values, palette='rainbow')
plt.show()

'''



# ---- Q1: Who won the highest margin by runs?
'''

val = df[df['won_by'] == 'Runs'].sort_values(by = 'margin', ascending=False )[['match_winner','margin']].head(1)
print(val)

'''



# ---- Q2: Which player had the highest individual score?
'''

val = df[df['highscore'] == df['highscore'].max()][['top_scorer', 'highscore']].head(1)
print(val)

'''



# ---- Q3: Which bowler had the best bowling figures?
'''

val = df[df['best_bowling_figure'] == df['best_bowling_figure'].max()]['best_bowling']
print(val)

'''



