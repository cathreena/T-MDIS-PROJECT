import numpy as np
import time

class MAMBAOptimizer:
    """
    MAMBA Optimization Algorithm (implemented as a basic PSO for this context).
    Optimizes micro-dose water delivery based on temperature and soil moisture.
    """

    def __init__(self, num_particles=30, max_iter=100, w=0.5, c1=1.5, c2=1.5):
        self.num_particles = num_particles
        self.max_iter = max_iter
        self.w = w  # Inertia weight
        self.c1 = c1  # Cognitive component
        self.c2 = c2  # Social component

    def calculate_tsi(self, temperature, air_humidity):
        """
        Calculate Thermal Stress Index (TSI).
        TSI indicates thermal stress based on temperature and humidity.
        """
        # Simplified TSI calculation: higher temperature and lower humidity increase stress
        tsi = temperature / (100 - air_humidity) if air_humidity < 100 else temperature / 1
        return tsi

    def get_crop_growth_stage(self, time_val):
        """
        Determine crop growth stage based on time.
        Simplified stages: Germination, Vegetative, Flowering, Maturity.
        """
        stages = ["Germination", "Vegetative", "Flowering", "Maturity"]
        stage_index = (time_val // 25) % len(stages)  # Change stage every 25 time units
        return stages[stage_index]

    def detect_stresses(self, temperature, current_moisture, air_humidity, ph, nutrients, tsi):
        """
        Detect various plant stresses based on sensor data.
        Returns a dict of stress indices (severity levels from 0 to 1).
        """
        stresses = {
            'water': max(0, (30 - current_moisture) / 30),  # Severity increases as moisture decreases below 30%
            'thermal': max(0, (temperature - 25) / 10) + max(0, (tsi - 0.5) / 0.5),  # Combined thermal and TSI stress
            'nutrient': max(0, (50 - min(nutrients.values())) / 50) + (1 if not (6 <= ph <= 7) else 0),  # Nutrient deficiency and pH imbalance
            'humidity': max(0, (40 - air_humidity) / 40)  # Severity increases as humidity decreases below 40%
        }
        return stresses

    def recommend_fertilizers(self, nutrients, ph):
        """
        Recommend fertilizer dosages for nutrient stress.
        Returns dict of N, P, K dosages in kg/ha.
        """
        recommendations = {'N': 0, 'P': 0, 'K': 0}
        if nutrients['N'] < 50:
            recommendations['N'] = (50 - nutrients['N']) * 0.1  # Example dosage calculation
        if nutrients['P'] < 50:
            recommendations['P'] = (50 - nutrients['P']) * 0.05
        if nutrients['K'] < 50:
            recommendations['K'] = (50 - nutrients['K']) * 0.08
        if not (6 <= ph <= 7):
            # For pH adjustment, recommend lime or sulfur, but simplify to NPK for now
            pass  # pH adjustment not directly fertilizer
        return recommendations

    def objective_function(self, water_amount, temperature, current_moisture, air_humidity, rainfall, ph, nutrients, stresses, target_moisture=50):
        """
        Objective function to minimize: water usage while maintaining optimal soil moisture.
        Penalizes deviation from target moisture, excessive water use, and considers environmental factors and stresses.
        """
        # Simulate moisture increase based on water amount, temperature, and rainfall
        # Higher temperature may require more water, rainfall can reduce need
        moisture_increase = water_amount * (1 + temperature / 100) - rainfall * 0.1
        new_moisture = current_moisture + moisture_increase

        # Penalty for deviation from target moisture
        moisture_penalty = abs(new_moisture - target_moisture)

        # Penalty for water usage (minimize water)
        water_penalty = water_amount

        # Adjust for air humidity: lower humidity may increase water need
        humidity_penalty = max(0, (50 - air_humidity) / 10)

        # Adjust for pH: optimal pH around 6-7
        ph_penalty = abs(ph - 6.5) * 2

        # Adjust for nutrients: assume balanced NPK reduces water need slightly
        nutrient_balance = (nutrients['N'] + nutrients['P'] + nutrients['K']) / 3
        nutrient_penalty = max(0, (100 - nutrient_balance) / 10)

        # Stress penalties: penalize based on stress severity
        stress_penalty = (stresses['water'] + stresses['thermal'] + stresses['humidity'] + stresses['nutrient']) * 50

        # Total cost
        cost = moisture_penalty + 0.1 * water_penalty + humidity_penalty + ph_penalty + nutrient_penalty + stress_penalty
        return cost

    def optimize(self, temperature, current_moisture, air_humidity, rainfall, ph, nutrients, water_bounds=(0, 10)):
        """
        Run MAMBA optimization to find optimal water amount.
        Returns optimal_water, fitness, iterations, decision_time, stresses, fertilizers.
        """
        start_time = time.time()

        # Detect stresses
        tsi = self.calculate_tsi(temperature, air_humidity)
        stresses = self.detect_stresses(temperature, current_moisture, air_humidity, ph, nutrients, tsi)
        fertilizers = self.recommend_fertilizers(nutrients, ph)

        # Initialize particles
        particles = np.random.uniform(water_bounds[0], water_bounds[1], (self.num_particles, 1))
        velocities = np.zeros((self.num_particles, 1))

        # Initialize personal bests
        pbest = particles.copy()
        pbest_fitness = np.array([self.objective_function(p[0], temperature, current_moisture, air_humidity, rainfall, ph, nutrients, stresses) for p in particles])

        # Initialize global best
        gbest_idx = np.argmin(pbest_fitness)
        gbest = pbest[gbest_idx].copy()
        gbest_fitness = pbest_fitness[gbest_idx]

        iterations = 0
        for iterations in range(self.max_iter):
            for i in range(self.num_particles):
                # Update velocity
                r1, r2 = np.random.rand(2)
                velocities[i] = (self.w * velocities[i] +
                                self.c1 * r1 * (pbest[i] - particles[i]) +
                                self.c2 * r2 * (gbest - particles[i]))

                # Update position
                particles[i] += velocities[i]

                # Clip to bounds
                particles[i] = np.clip(particles[i], water_bounds[0], water_bounds[1])

                # Evaluate fitness
                fitness = self.objective_function(particles[i][0], temperature, current_moisture, air_humidity, rainfall, ph, nutrients, stresses)

                # Update personal best
                if fitness < pbest_fitness[i]:
                    pbest[i] = particles[i].copy()
                    pbest_fitness[i] = fitness

                    # Update global best
                    if fitness < gbest_fitness:
                        gbest = particles[i].copy()
                        gbest_fitness = fitness

        decision_time = time.time() - start_time
        return gbest[0], gbest_fitness, iterations + 1, decision_time, stresses, fertilizers
