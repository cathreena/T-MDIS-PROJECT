import pandas as pd

class SensorData:
    """
    Loads sensor data from a CSV dataset for temperature and soil moisture.
    Cycles through the dataset for simulation.
    """

    def __init__(self, data_file='data.csv'):
        self.data = pd.read_csv(data_file)
        self.index = 0

    def get_temperature(self):
        """
        Get current temperature from the dataset.
        """
        temp = self.data.iloc[self.index]['Temperature']
        self.index = (self.index + 1) % len(self.data)
        return temp

    def get_soil_moisture(self):
        """
        Get current soil moisture from the dataset.
        """
        moisture = self.data.iloc[self.index]['Soil Moisture']
        self.index = (self.index + 1) % len(self.data)
        return moisture

    def get_soil_humidity(self):
        """
        Get current soil humidity from the dataset.
        """
        humidity = self.data.iloc[self.index][' Soil Humidity']
        self.index = (self.index + 1) % len(self.data)
        return humidity

    def get_time(self):
        """
        Get current time from the dataset.
        """
        time_val = self.data.iloc[self.index]['Time']
        self.index = (self.index + 1) % len(self.data)
        return time_val

    def get_air_temperature(self):
        """
        Get current air temperature from the dataset.
        """
        air_temp = self.data.iloc[self.index]['Air temperature (C)']
        self.index = (self.index + 1) % len(self.data)
        return air_temp

    def get_wind_speed(self):
        """
        Get current wind speed from the dataset.
        """
        wind_speed = self.data.iloc[self.index]['Wind speed (Km/h)']
        self.index = (self.index + 1) % len(self.data)
        return wind_speed

    def get_air_humidity(self):
        """
        Get current air humidity from the dataset.
        """
        air_humidity = self.data.iloc[self.index]['Air humidity (%)']
        self.index = (self.index + 1) % len(self.data)
        return air_humidity

    def get_wind_gust(self):
        """
        Get current wind gust from the dataset.
        """
        wind_gust = self.data.iloc[self.index]['Wind gust (Km/h)']
        self.index = (self.index + 1) % len(self.data)
        return wind_gust

    def get_pressure(self):
        """
        Get current pressure from the dataset.
        """
        pressure = self.data.iloc[self.index]['Pressure (KPa)']
        self.index = (self.index + 1) % len(self.data)
        return pressure

    def get_ph(self):
        """
        Get current pH from the dataset.
        """
        ph = self.data.iloc[self.index]['ph']
        self.index = (self.index + 1) % len(self.data)
        return ph

    def get_rainfall(self):
        """
        Get current rainfall from the dataset.
        """
        rainfall = self.data.iloc[self.index]['rainfall']
        self.index = (self.index + 1) % len(self.data)
        return rainfall

    def get_nutrients(self):
        """
        Get current nutrients (N, P, K) from the dataset.
        """
        n = self.data.iloc[self.index]['N']
        p = self.data.iloc[self.index]['P']
        k = self.data.iloc[self.index]['K']
        self.index = (self.index + 1) % len(self.data)
        return {'N': n, 'P': p, 'K': k}

    def get_status(self):
        """
        Get current status from the dataset.
        """
        status = self.data.iloc[self.index]['Status']
        self.index = (self.index + 1) % len(self.data)
        return status
