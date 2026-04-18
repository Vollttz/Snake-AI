from IPython import display
import matplotlib.pyplot as plt

def plot(scores, mean_scores):
    # 1. Clear previous output
    display.clear_output(wait=True)
    
    # 2. Clear the figure canvas (optional, but good practice if you reuse figures)
    plt.clf() 
    
    # 3. DRAW ALL NEW DATA ONTO THE FIGURE
    plt.title('Training...')
    plt.xlabel('Number of Games')
    plt.ylabel('Score')
    plt.plot(scores, label='Score')
    plt.plot(mean_scores, label='Mean Score')
    plt.ylim(ymin=0)
    
    # Optional: Add text annotations for final values
    plt.text(len(scores)-1, scores[-1], str(scores[-1]))
    plt.text(len(mean_scores)-1, mean_scores[-1], str(mean_scores[-1]))
    
    # 4. DISPLAY the newly drawn figure
    display.display(plt.gcf())