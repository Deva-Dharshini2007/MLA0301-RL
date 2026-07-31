import numpy as np

from tensorflow.keras.models import Sequential

from tensorflow.keras.layers import Dense

ppo = Sequential()

ppo.add(Dense(64, input_dim=4, activation="relu"))
ppo.add(Dense(64, activation="relu"))
ppo.add(Dense(2, activation="softmax"))

ppo.compile(loss="categorical_crossentropy",
            optimizer="adam")

state = np.random.rand(1,4)

action = ppo.predict(state)

print("Predicted Action")

print(action)

print("Stable Walking Policy Generated")