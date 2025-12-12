from ppo_improved import train_model as ppo_train_model
from a2c_car_train import train_model as a2c_train_model

if __name__ == "__main__":
    ppo_train_model()
    a2c_train_model()