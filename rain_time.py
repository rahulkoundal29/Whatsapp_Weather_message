import requests
from twilio.rest import Client
from dotenv import load_dotenv
import os
load_dotenv()
api_key=os.getenv("API_KEY")
city="shimla"
url=f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}"
sid_id=os.getenv("SID_ID")
auth_token=os.getenv("AUTH_ID")
from_msg=os.getenv("FROM_PHONE_NO")
to_msg=os.getenv("TO_PHONE_NO")
client=Client(sid_id,auth_token)
try:
    response=requests.get(url)
    response.raise_for_status()
    data=response.json()
    will_rain=False
    rain_times=[]
    for i in range(4):
        weather_data=data["list"][i]['weather'][0]['main']
        rain_timing=data['list'][i]['dt_txt']
        if weather_data=="Rain":
            rain_times.append(rain_timing)
        
    if rain_times:
        send_message=f"Weather for : {city} \nWeather Condition : {weather_data} \n Its Gonna Rain at : \n "
        for timing in rain_times:
            send_message +=f"{timing} \n"
        send_message+=f"\n Note: Please carry umbrella "  
        message=client.messages.create(body=send_message,from_=from_msg,to=to_msg)
        print("done")
        
    
    
except Exception as e:
    print("error :",e)
    
