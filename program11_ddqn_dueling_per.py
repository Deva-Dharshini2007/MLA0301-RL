import numpy as np

from tensorflow.keras.models import Model

from tensorflow.keras.layers import Input, Dense

input_layer = Input(shape=(4,))

shared = Dense(64, activation="relu")(input_layer)

value = Dense(1)(shared)

advantage = Dense(2)(shared)

model = Model(inputs=input_layer, outputs=[value, advantage])

state = np.random.rand(1,4)

value_output, advantage_output = model.predict(state)

print("State Value")

print(value_output)

print("Advantage")

print(advantage_output)