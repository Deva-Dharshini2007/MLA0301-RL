import numpy as np

from tensorflow.keras.models import Sequential

from tensorflow.keras.layers import Dense

actor = Sequential()

actor.add(Dense(24, input_dim=4, activation="relu"))
actor.add(Dense(2, activation="softmax"))

critic = Sequential()

critic.add(Dense(24, input_dim=4, activation="relu"))
critic.add(Dense(1))

actor.compile(loss="categorical_crossentropy",
              optimizer="adam")

critic.compile(loss="mse",
               optimizer="adam")

state = np.random.rand(1,4)

action = actor.predict(state)

value = critic.predict(state)

print("Actor Output")

print(action)

print("Critic Value")

print(value)