from sklearn.ensemble import IsolationForest
import numpy as np

# Historical data simulation (CPU, Memory, Disk)
data = np.random.rand(100, 3)
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(data)

def detect_anomaly(sample):
    return model.predict([sample])[0] == -1

if __name__ == "__main__":
    test = [0.7,0.8,0.5]
    if detect_anomaly(test):
        print("Anomaly detected!")
    else:
        print("Normal behavior")
