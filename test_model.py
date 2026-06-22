import joblib

model = joblib.load("model/placement_model.pkl")

result = model.predict([
    [8.5,4,1,85,80,78]
])

print(result)