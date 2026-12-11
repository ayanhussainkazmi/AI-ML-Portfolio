import pandas as pd

df = pd.read_csv("titanic.csv")
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["SexNum"] = df["Sex"].map({"male" : 1 , "female" : 0})
df["Familysize"]= df["SibSp"] + df["Parch"] + 1

X= df [["SexNum" ,"Pclass" ,"Age" , "Familysize" , "Fare"]]
Y= df["Survived"]
print(X.shape)
print(Y.shape)




from sklearn.model_selection import train_test_split

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)

from sklearn.linear_model import LogisticRegression

model= LogisticRegression()
model.fit(X_train, Y_train)

from sklearn.metrics import accuracy_score
predictions= model.predict(X_test) 
print(accuracy_score(Y_test , predictions))


from sklearn.metrics import confusion_matrix
print(confusion_matrix(Y_test, predictions))

from sklearn.tree import DecisionTreeClassifier

dt_model = DecisionTreeClassifier(max_depth= 3, random_state=42)
dt_model.fit(X_train,Y_train)
dt_pred = dt_model.predict(X_test)
print("Tree accuracy:" , accuracy_score(Y_test,dt_pred))

from sklearn.metrics import confusion_matrix
print(confusion_matrix(Y_test,dt_pred))