import matplotlib.pyplot as plt


def visualize_signal(signal, class_name):
    plt.figure(figsize=(12, 4))
    plt.plot(signal)
    plt.title(f"Motor Vibration Signal - {class_name}")
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.tight_layout()
    plt.show()


visualize_signal(normal_signal, "Normal")
visualize_signal(inner_signal, "Inner")
visualize_signal(outer_signal, "Outer")
visualize_signal(ball_signal, "Ball")