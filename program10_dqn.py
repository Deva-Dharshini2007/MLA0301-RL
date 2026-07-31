import numpy as np

from tensorflow.keras.models import Sequential

from tensorflow.keras.layers import Dense

model = Sequential()

model.add(Dense(24, input_dim=4, activation="relu"))

model.add(Dense(24, activation="relu"))

model.add(Dense(2, activation="linear"))

model.compile(loss="mse", optimizer="adam")

state = np.random.rand(1,4)

prediction = model.predict(state)

print("Q Values")

print(prediction)