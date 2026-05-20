import streamlit as st
import requests

api_url = 'http://127.0.0.1:9007/predict'

st.title('Employee')



Over_Employee = st.selectbox('Сильно влияет на утомление и выгорание', ['Yes', 'No'])
Monthly_Employee = st.number_input('Финансовый фактор', min_value=0)
DistanceFromHome_Employee = st.number_input('Далеко ездить — чаще увольняются', min_value=0)
JobSatisfaction_Employee = st.number_input('Удовлетворенность работой', min_value=0)
Age_Employee = st.number_input('Молодые — более мобильны', min_value=0)
EnvironmentSatisfaction_Employee = st.number_input('Влияние среды', min_value=0)
YearsAtCompany_Employee = st.number_input('Долгожители менее склонны к уходу',min_value=0)
WorkLifeBalance_Employee = st.number_input('Баланс работа/жизнь важен', min_value=0)
Gender_Employee = st.selectbox('Пол', ['Female', 'Male'])
BusinessTravel_Employee = st.selectbox('BusinessTravel', ['Travel_Rarely', 'Travel_Frequently'])
JobRole_Employee = st.selectbox('Некоторые роли чаще покидают', ['Human Resources' ,'Laboratory Technician' ,'Manager' ,'Manufacturing Director' ,'Research Director' ,'Research Scientist' ,'Sales Executive' ,'Sales Representative'])



employee_data = {
    'OverTime': Over_Employee,
    'MonthlyIncome': Monthly_Employee,
    'DistanceFromHome': DistanceFromHome_Employee,
    'JobSatisfaction': JobSatisfaction_Employee,
    'Age': Age_Employee,
    'EnvironmentSatisfaction': EnvironmentSatisfaction_Employee,
    'YearsAtCompany': YearsAtCompany_Employee,
    'WorkLifeBalance': WorkLifeBalance_Employee,
    'Gender': Gender_Employee,
    'BusinessTravel': BusinessTravel_Employee,
    'JobRole': JobRole_Employee
}

if st.button('Предсказать'):
    try:
        answer = requests.post(api_url, json=employee_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f"Result: {result.get('Predict')}")
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось соединиться с API')