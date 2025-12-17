import time
from sensors import SensorData
from mamba_optimizer import MAMBAOptimizer
from irrigation import IrrigationController

def format_output(cycle, temp, moisture, humidity, tsi, growth_stage, decision, water, fitness, iterations, decision_time, stresses, fertilizers):
    print(f"\n--- Cycle {cycle} ---")
    print(f"Temperature: {temp:.2f}°C")
    print(f"Soil Moisture: {moisture:.2f}%")
    print(f"Humidity: {humidity:.2f}%")
    print(f"Thermal Stress Index (TSI): {tsi:.2f}")
    print(f"Crop Growth Stage: {growth_stage}")
    print(f"Stress Indices: Water={stresses['water']:.2f}, Thermal={stresses['thermal']:.2f}, Nutrient={stresses['nutrient']:.2f}, Humidity={stresses['humidity']:.2f}")
    print(f"Fertilizer Recommendations: Nitrogen={fertilizers['N']:.2f} kg/ha, Phosphorus={fertilizers['P']:.2f} kg/ha, Potassium={fertilizers['K']:.2f} kg/ha")
    print(f"Automatic Irrigation Decision: {decision}")
    print("\nMAMBA Optimization:")
    print(f"- Best Fitness Value: {fitness:.4f}")
    print(f"- Optimal Water Amount: {water:.2f} liters")
    print(f"- Iterations: {iterations}")
    print(f"- Decision Time: {decision_time:.3f} seconds")
    if "ON" in decision:
        print(f"Delivering {water:.2f} liters of water...")
        fertilizer_names = {'N': 'Nitrogen', 'P': 'Phosphorus', 'K': 'Potassium'}
        fertilizer_msg = ", ".join([f"{fertilizer_names[name]}={amount:.2f} kg/ha" for name, amount in fertilizers.items() if amount > 0])
        if fertilizer_msg:
            print(f"Irrigating the crop with {water:.2f} liters of water and applying fertilizers ({fertilizer_msg}) to alleviate detected stresses.")
        else:
            print(f"Irrigating the crop with {water:.2f} liters of water to alleviate detected stresses.")
    else:
        print("Stopping irrigation...")

def main():
    print("Starting T-MDIS System...")

    sensors = SensorData()
    optimizer = MAMBAOptimizer()
    irrigation = IrrigationController()

    CYCLE_DURATION = 4  # 4 seconds per cycle
    max_cycles = 4

    # Summary variables
    total_cycles = 0
    total_water_used = 0.0
    total_irrigation_cycles = 0
    stress_counts = {'water': 0, 'thermal': 0, 'nutrient': 0, 'humidity': 0}
    fertilizer_totals = {'N': 0.0, 'P': 0.0, 'K': 0.0}
    total_decision_time = 0.0

    for cycle in range(1, max_cycles + 1):
        temp = sensors.get_temperature()
        moisture = sensors.get_soil_moisture()
        humidity = sensors.get_soil_humidity()
        air_humidity = sensors.get_air_humidity()
        rainfall = sensors.get_rainfall()
        ph = sensors.get_ph()
        nutrients = sensors.get_nutrients()
        status = sensors.get_status()
        time_val = sensors.get_time()

        tsi = optimizer.calculate_tsi(temp, air_humidity)
        growth_stage = optimizer.get_crop_growth_stage(time_val)
        stresses = optimizer.detect_stresses(temp, moisture, air_humidity, ph, nutrients, tsi)
        fertilizers = optimizer.recommend_fertilizers(nutrients, ph)

        # Automatic irrigation decision based on stresses
        irrigate = stresses['water'] or stresses['thermal'] or stresses['humidity']

        if irrigate:
            optimal_water, fitness, iterations, decision_time, stresses, fertilizers = optimizer.optimize(temp, moisture, air_humidity, rainfall, ph, nutrients)
            irrigation.deliver_water(optimal_water)
            decision = "ON"
        else:
            decision = "OFF"
            optimal_water = 0
            fitness = 0
            iterations = 0
            decision_time = 0

        # Print formatted output
        format_output(cycle, temp, moisture, humidity, tsi, growth_stage, decision, optimal_water, fitness, iterations, decision_time, stresses, fertilizers)

        # Update summary variables
        total_cycles += 1
        if irrigate:
            total_irrigation_cycles += 1
        for stress, index in stresses.items():
            if index > 0:
                stress_counts[stress] += 1
        for nutrient, amount in fertilizers.items():
            fertilizer_totals[nutrient] += amount
        total_decision_time += decision_time

        # Print irrigation plan and saving if irrigating
        if irrigate:
            dose_size, pulses, interval = irrigation.create_micro_dose_plan(optimal_water)
            saving = irrigation.calculate_water_saving(optimal_water)
            print(f"Irrigation Plan: Dose Size {dose_size:.2f}L, Pulses {pulses}, Interval {interval}min")
            print(f"Water Saving: {saving:.1f}%")

        print(f"Waiting {CYCLE_DURATION} seconds for the next cycle...")
        time.sleep(CYCLE_DURATION)

    print("\n--- Summary ---")
    print(f"Total Cycles Run: {total_cycles}")
    print(f"Total Irrigation Cycles: {total_irrigation_cycles}")
    print(f"Total Water Used: {irrigation.get_total_water_used():.2f} liters")
    print(f"Average Water per Cycle: {irrigation.get_total_water_used() / total_cycles:.2f} liters")
    print(f"Total Decision Time: {total_decision_time:.3f} seconds")
    print(f"Average Decision Time per Cycle: {total_decision_time / total_cycles:.3f} seconds")
    print("\nStress Detection Summary:")
    for stress, count in stress_counts.items():
        print(f"- {stress.replace('_', ' ').title()}: {count} cycles")
    print("\nFertilizer Recommendations Summary:")
    for nutrient, total in fertilizer_totals.items():
        print(f"- Total {nutrient}: {total:.2f} kg/ha")
    print("\nT-MDIS System completed and turned off automatically.")

if __name__ == "__main__":
    main()
