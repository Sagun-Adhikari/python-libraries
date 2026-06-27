import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
# load dataset
df=pd.read_csv("train.csv")
print(df.head());
# select imp column
df=df[["Survived","Pclass","Sex","Age","Fare"]]
print(df.head())
# filling missing value
imputer = SimpleImputer(strategy="mean")
df["Age"] = imputer.fit_transform(df[["Age"]])

# convert sex text -> number
encoder=LabelEncoder()
df["Sex"]=encoder.fit_transform(df["Sex"])
print(df.head())

# split to feature and target
X=df[["Pclass","Sex","Age","Fare"]]
y=df["Survived"]

# trai and splitt
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# scaling
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
model = LogisticRegression()

model.fit(X_train, y_train)
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)
print(y_pred)