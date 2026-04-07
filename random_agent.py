import gymnasium as gym
import numpy as np

cliffEnv = gym.make("CliffWalking-v1",render_mode="ansi")

done = False
state, _ = cliffEnv.reset()

while not done:
    print(cliffEnv.render())
    action = int(np.random.randint(0,4))
    print(state,"--->",["up","right","down","left"][action])
    state, reward, terminated, truncated, _ = cliffEnv.step(action) 
    done = terminated or truncated
    
cliffEnv.close()