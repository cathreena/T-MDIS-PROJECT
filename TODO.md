# TODO: Integrate CSV Data into T-MDIS System and Add Stress Detection and Fertilizer Recommendations with Automatic Irrigation

## Tasks
- [x] Update sensors.py: Add methods for get_ph, get_rainfall, get_nutrients (dict N,P,K), get_status, get_air_humidity, get_soil_humidity, get_air_temperature, get_wind_speed, get_pressure, get_wind_gust, get_time
- [x] Modify MAMBAOptimizer: Update objective_function to consider air humidity, rainfall, ph, nutrients. Add logic for Thermal Stress Index, Crop Growth Stage. Return more details like iterations, decision time.
- [x] Update IrrigationController: Add micro-dose irrigation plan with dose size, pulses, interval. Calculate water saving.
- [x] Update main.py: Check Status; if "ON", optimize and deliver; if "OFF", skip. Print detailed output like Temperature, Soil Moisture, Humidity, TSI, Crop Stage, Optimization details, Irrigation Plan, Water Saving, Decision Time.
- [x] Add stress detection: Water (moisture < 30%), Thermal (temp > 35°C or TSI > 0.5), Nutrient (N/P/K < 50 or pH not 6-7), Humidity (air humidity < 40%).
- [x] Add fertilizer recommendations for nutrient stress with dosages.
- [x] Modify MAMBAOptimizer: Add detect_stresses method, recommend_fertilizers method, update objective_function to penalize stresses, update optimize to return water and fertilizers.
- [x] Update main.py: Detect stresses, get recommendations, include in output.
- [x] Make irrigation start/stop automatically based on detected stresses (e.g., irrigate if water stress detected).
- [x] Change cycle duration to 4 seconds.

## Progress
- [x] Analyze current code and CSV structure
- [x] Create plan and get user approval
- [x] Implement integration in main.py
- [x] Implement stress detection and fertilizer recommendations
- [x] Implement automatic irrigation control
- [x] Run only 4 cycles and provide detailed summary at end
