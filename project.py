import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import streamlit as st
st.title("disease prediction")
data=pd.read_excel(r"d1_d2.xlsx")
# data=data.drop('Unnamed: 0',axis=1)
print(data.columns)
x=data[['age','cp', 'trestbps', 'chol', 'thalach','exang', 'oldpeak']]
y=data['disease']
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)
model=LogisticRegression()
model.fit(x_train,y_train)
age=st.number_input("enter your age:")
cp=st.number_input("enter your cp:")
trestbps=st.number_input("enter your trestbps:")
chol=st.number_input("enter your chol:")
thalach=st.number_input("enter your thalac:")
exang=st.number_input("enter your exang:")
oldpeak=st.number_input("enter your oldpeak:")
bt=st.button("SUBMIT")
if bt:
    predicted=model.predict([[age,cp,trestbps,chol,thalach,exang,oldpeak]])
    st.write("predicted value:",predicted)