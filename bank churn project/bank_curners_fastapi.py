#                                        FastAPI  code
from fastapi import FastAPI,Request
import time,logging
from contextlib import asynccontextmanager
import uuid
from typing import Literal
from pydantic import BaseModel,Field 
import pandas as pd 
import joblib
app = FastAPI()



logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("BankChurners_api")

@asynccontextmanager 
async def lifespan(app:FastAPI):
        app.state.model = joblib.load("bank_churn_model.pkl")
        
        
        yield
app =FastAPI(lifespan=lifespan)



@app.middleware("http")
async def monitoring_middleware(request: Request, call_next):
    request_id = str(uuid.uuid4())
    start_time = time.perf_counter()

    try:
        response = await call_next(request)

    except Exception:
        duration = time.perf_counter() - start_time

        logger.exception(
            "Unhandled error | request_id=%s | method=%s | path=%s | duration=%.4fs",
            request_id,
            request.method,
            request.url.path,
            duration,
        )
        raise

    duration = time.perf_counter() - start_time

    logger.info(
        "Request completed | request_id=%s | method=%s | path=%s | status=%s | duration=%.4fs",
        request_id,
        request.method,
        request.url.path,
        response.status_code,
        duration,
    )

    response.headers["X-Request-ID"] = request_id
    response.headers["X-Process-Time"] = f"{duration:.4f}"

    return response

class bank_Churn(BaseModel):
    Total_Trans_Ct : float = Field(ge = 0   , le=200)
    Total_Trans_Amt: float = Field(ge = 0   , le=20000)
    Total_Relationship_Count : float = Field(gt = 0 , le=7)
    Total_Revolving_Bal : float = Field(ge = 0 , le=3000)
    Months_Inactive_12_mon : float = Field(ge = 0,le=7)
    Total_Amt_Chng_Q4_Q1 : float = Field(ge = 0 , le=4)
    Total_Ct_Chng_Q4_Q1	: float = Field(ge = 0 , le=4)
    Contacts_Count_12_mon	: float = Field(ge =0 ,le=7)
    Credit_Limit : float = Field(ge = 0 , le=40000)
    Avg_Utilization_Ratio : float = Field(ge = 0 , le=1)

    
    
    model_config = {
                    "json_schema_extra":{
                            "examples":[
                                    {                    
                                        'Total_Trans_Ct' : 64.8,
                                        'Total_Trans_Amt' : 4404.0,
                                        'Total_Relationship_Count': 3.8,
                                        'Total_Revolving_Bal' : 1162.8,
                                        'Months_Inactive_12_mon' : 2.3,
                                        'Total_Amt_Chng_Q4_Q1'	: .7,
                                        'Total_Ct_Chng_Q4_Q1' : .7,	
                                        'Contacts_Count_12_mon'	: 2.4,
                                        'Credit_Limit'	: 8631.9,
                                        'Avg_Utilization_Ratio' : .27    
                                    }
                            ]
                    }
            }
@app.post("/prediction/")
async def bank_churn(features : bank_Churn ):
    model = app.state.model 
    data = (pd.DataFrame(
        {
            "Total_Trans_Ct" : [features.Total_Trans_Ct],
            "Total_Trans_Amt" : [features.Total_Trans_Amt],
            "Total_Relationship_Count" : [features.Total_Relationship_Count],
            "Total_Revolving_Bal" : [features.Total_Revolving_Bal],
            "Months_Inactive_12_mon" : [features.Months_Inactive_12_mon],
            "Total_Amt_Chng_Q4_Q1" : [features.Total_Amt_Chng_Q4_Q1],
            "Total_Ct_Chng_Q4_Q1" : [features.Total_Ct_Chng_Q4_Q1],
            "Contacts_Count_12_mon" : [features.Contacts_Count_12_mon],
            "Credit_Limit" : [features.Credit_Limit],
            "Avg_Utilization_Ratio" : [features.Avg_Utilization_Ratio]
            
            
        }
    ))
    Prediction= model.predict_proba(data)
    Prediction = Prediction.tolist()
    return {
        "prediction" :Prediction
    
    }



