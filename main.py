from fastapi import FastAPI
import uvicorn
import joblib
from pydantic import BaseModel

employee_model = joblib.load('employee_tree_model.pkl')
employee_scaler = joblib.load('scaler_employee.pkl')

employee_app = FastAPI()

class EmployeeSchema(BaseModel):
    OverTime: str
    MonthlyIncome: int
    DistanceFromHome: int
    JobSatisfaction: int
    Age: int
    EnvironmentSatisfaction: int
    YearsAtCompany: int
    WorkLifeBalance: int
    Gender: str
    BusinessTravel: str
    JobRole: str

@employee_app.post('/predict', response_model=dict)
async def predict_employee(employee: EmployeeSchema):
    employee_data = employee.dict()



    OverTime = employee_data.pop('OverTime')
    OverTime_1_0 = [
        1 if OverTime == 'Yes' else 0
    ]

    Gender = employee_data.pop('Gender')
    Gender_1_0 = [
        1 if Gender == 'Female' else 0,
    ]

    BusinessTravel = employee_data.pop('BusinessTravel')
    BusinessTravel_1_0 = [
        1 if BusinessTravel == 'Travel_Rarely' else 0,
    ]

    JobRole = employee_data.pop('JobRole')
    JobRole_1_0 = [
        1 if JobRole == 'Human Resources' else 0,
        1 if JobRole == 'Laboratory Technician' else 0,
        1 if JobRole == 'Manager' else 0,
        1 if JobRole == 'Manufacturing Director' else 0,
        1 if JobRole == 'Research Director' else 0,
        1 if JobRole == 'Research Scientist' else 0,
        1 if JobRole == 'Sales Executive' else 0,
        1 if JobRole == 'Sales Representative' else 0,
    ]


    data = list(employee_data.values()) + OverTime_1_0 + Gender_1_0 + BusinessTravel_1_0 + JobRole_1_0

    scaled_data = employee_scaler.transform([data])
    pred = employee_model.predict(scaled_data)[0]
    new_data = 'Yes' if pred == 1 else 'No'
    return {'Predict': new_data}

if __name__ == '__main__':
    uvicorn.run(employee_app, host='127.0.0.1', port=9007)