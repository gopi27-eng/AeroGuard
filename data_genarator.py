import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_aviation_data(records=100):
    data = []
    tails = ['VT-GOP', 'VT-BORA', 'VT-QUIK', 'VT-JET']
    airports = ['HYD', 'DEL', 'BOM', 'BLR', 'GAU', 'CCU']
    weather = ['Clear', 'Rain', 'Thunderstorm', 'Fog']
    
    start_date = datetime(2026, 5, 10, 8, 0)
    
    for i in range(records):
        sched = start_date + timedelta(hours=i*2)
        # Randomly add 0 to 120 minutes of delay
        delay_min = np.random.choice([0, 5, 10, 45, 90, 120], p=[0.4, 0.2, 0.1, 0.1, 0.1, 0.1])
        actual = sched + timedelta(minutes=int(delay_min))
        
        data.append({
            "flight_id": f"QJ{100+i}",
            "tail_number": np.random.choice(tails),
            "origin": np.random.choice(airports),
            "destination": np.random.choice(airports),
            "scheduled_departure": sched.strftime('%Y-%m-%d %H:%M'),
            "actual_departure": actual.strftime('%Y-%m-%d %H:%M'),
            "cargo_weight_kg": np.random.randint(5000, 18000),
            "weather_condition": np.random.choice(weather),
            "delay_minutes": delay_min
        })
    
    df = pd.DataFrame(data)
    df.to_csv('flights_dummy_data.csv', index=False)
    print("Successfully generated flights_dummy_data.csv")

if __name__ == "__main__":
    generate_aviation_data(50)