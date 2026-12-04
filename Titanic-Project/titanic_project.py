import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("titanic.csv")
# print(df["Survived"].sum())
# print(df["Survived"].count())
# print(df["Survived"].mean())
# print(df["Survived"].sum() / df["Survived"].mean())
# print(df.groupby("Sex")["Survived"].mean())


# df["FamilySize"]= df["SibSp"]+ df["Parch"]+1
# print(df["FamilySize"].head())
# df.groupby("FamilySize")["Survived"].mean().plot(kind="bar")
# plt.xlabel("Family Size")
# plt.ylabel("Survival Rate")
# plt.show()
# df["SexNum"]= df["Sex"].map({"male":1  , "female" :0})
# print(df[["SexNum" , "Sex"]].head())
# print(pd.get_dummies(df["Embarked"] ,dtype=int).head())
# print(pd.get_dummies(df["Embarked"],dtype=int).sum())
# print(df.groupby("Embarked")["Survived"].mean())
# print(pd.crosstab(df["Embarked"],df["Pclass"]))
# print(pd.crosstab(df["Embarked"],df["Sex"]))
# print(df.groupby())
# print(pd.get_dummies(df["Pclass"] ,dtype= int).head())
print(pd.crosstab(df["Embarked"],df["Sex"]))