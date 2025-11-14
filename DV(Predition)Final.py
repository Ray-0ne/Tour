import matplotlib.pyplot as plt
import plotly.express as px
import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
import plotly.io as pio
import seaborn as sns
import sklearn
''' color = ['gray', 'aquamarine', 'pink', 'lightgreen', 'coral', 'yellow', 'b', 'g', 'r', 'c', 'm', 'y' ] '''
pd.set_option('display.max_columns', None)
pd.set_option('max_colwidth', None)
df = pd.read_csv(r"../GE_docs/Diff/Data set year wise Total.csv")
dy = df.to_dict()

#print(df)
x = df.keys()
T_2013 = df["2013 - DTVs"][0] + df["2013 - FTVs"][0]
T_2014 = df["2014 - DTVs"][0] + df["2014 - FTVs"][0]
T_2015 = df["2015 - DTVs"][0] + df["2015 - FTVs"][0]
T_2016 = df["2016 - DTVs"][0] + df["2016 - FTVs"][0]
T_2017 = df["2017 - DTVs"][0] + df["2017 - FTVs"][0]
T_2018 = df["2018 - DTVs"][0] + df["2018 - FTVs"][0]
T_2019 = df["2019 - DTVs"][0] + df["2019 - FTVs"][0]
T_2020 = df["2020 - DTVs"][0] + df["2020 - FTVs"][0]
T_2021 = df["2021 - DTVs"][0] + df["2021 - FTVs"][0]
T_2022 = 1731010000 + 6191399   # DTVs + FTVs using gov site latest data
T_2023 = 0000000000 + 9236108   # DTVs + FTVs using internet and wasn't able to find DTVs of 2023
T = [T_2013, T_2014, T_2015, T_2016, T_2017, T_2018, T_2019, T_2020, T_2021]
Y = ['2013', "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021"]
T1 = [T_2013, T_2014, T_2015, T_2016, T_2017, T_2018, T_2019, T_2020, T_2021, T_2022]
Y1 = ['2013', "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022"]
O_Data = {"T": T, "Y": Y}
N_Data = {"T1": T1, "Y1": Y1}

fig1 = plt.subplots(figsize=(10, 5))
sns.barplot(x=Y, y=T, palette='viridis', hue=Y)
plt.plot(Y, T, c='k')
plt.xlabel("Years")
plt.ylabel("Tourists Arrivals")
plt.title("Yearly Tourists Arrival")


# adding the constant term
c = sm.add_constant(T)

result = sm.OLS(T, c).fit()

#print(result.summary())
# const       9.835e-07
# x1             1.0000

# finding the maximum and minimum
# values of x, to get the
# range of data
max_x = max(T)
min_x = min(T)

# range of values for plotting
# the regression line
x = np.arange(min_x, max_x, 150000000)

# the substituted equation
y = x + 98350000

T_2023 = y[9]- 98350000

T2 = [T_2013, T_2014, T_2015, T_2016, T_2017, T_2018, T_2019, T_2020, T_2021, T_2022, T_2023]
Y2 = ['2013', "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023"]




# plotting the regression line
fig2 = plt.subplots(figsize=(10, 5))
#fig.('Prediction Using Data Till 2021.')('Testing Prediction Using Data Of 2022 in it.')
sns.regplot(df, x=Y, y=T, fit_reg= False)
plt.plot(y, 'r', )
plt.xlabel("Years")
plt.ylabel("Tourists Arrivals")
plt.title("Prediction Using Data Till 2021")
fig3 = plt.subplots(figsize=(10, 5))
sns.regplot(df, x=Y1, y=T1, fit_reg= False)
plt.plot(y, 'r')
plt.xlabel("Years")
plt.ylabel("Tourists Arrivals")
plt.title("Testing Prediction Using Data Point Of 2022 in it")

#After Predicting

T_2023 = y[9]- 98350000

T2 = [T_2013, T_2014, T_2015, T_2016, T_2017, T_2018, T_2019, T_2020, T_2021, T_2022, T_2023]
Y2 = ['2013', "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023"]

fig4 = plt.subplots(figsize=(10, 5))
sns.barplot(x=Y2, y=T2, palette='viridis', hue=Y2)
plt.plot(Y2, T2, c='k')
plt.xlabel("Years")
plt.ylabel("Tourists Arrivals")
plt.title("Predicted Yearly Tourists Arrival")
plt.show()

print("As we predicted 2023 data & have FTA using online sources We can estimate the DTV which is - {}.".format(T_2023 - 9236108))