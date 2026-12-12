from state import *

state = create_state("\n Generate a password and tell me current time", max_steps=5)
print("Initial state : ", state)

add_action(state, "generate_password")

record_observation(
    state,
    "generate_password",
    "Password : 'XyZ123!@#'"
)

next_step(state)
print("State after one itenrartion : ", state)

finish(
    state,"Password generated and current time is 2024-06-15 10:30:00")

print("Final state : ", state)