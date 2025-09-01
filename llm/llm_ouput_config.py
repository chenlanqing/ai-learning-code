import torch
import torch.nn.functional as F
import numpy as np

# numpy 与 torch 如果版本冲突，需要将 numpy 降级为：1.26.4
inputs = np.array([[2.0, 1.0, 0.1]])
def calculate(temperature):
    logits = torch.tensor(inputs / temperature)

    softmax_scores = F.softmax(logits, dim=1)

    print(f"temperature = {temperature} {softmax_scores.cpu().numpy()}")

if __name__ == "__main__":
    calculate(1.0)
    calculate(0.1)
    calculate(10)