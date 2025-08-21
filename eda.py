# eda.py
import matplotlib.pyplot as plt

def plot_model_comparison():
    models = ['Baseline', 'Model A', 'Model B']
    accuracies = [0.70, 0.85, 0.82]

    plt.bar(models, accuracies)
    plt.title('Model Accuracy Comparison')
    plt.ylabel('Accuracy')
    plt.show()

if __name__ == "__main__":
    plot_model_comparison()
