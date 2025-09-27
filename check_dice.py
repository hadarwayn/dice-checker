# Import the necessary library for statistical tests
import numpy as np
from scipy.stats import chisquare

def check_dice_fairness():
    """
    This program takes a series of dice rolls from the user,
    calculates the p-value using a Chi-Squared test, and
    concludes if the die is likely fair or biased.
    """
    print("--- Dice Fairness Checker ---")
    
    # Get the user's input
    input_str = input("Enter your dice rolls, separated by spaces (e.g., 1 2 2 2 2): ")
    
    # --- Data Processing ---
    try:
        # Convert the string of rolls into a list of numbers
        rolls = [int(roll) for roll in input_str.split()]
        total_rolls = len(rolls)
        
        # Check for invalid dice numbers
        if any(r < 1 or r > 6 for r in rolls):
            print("\nError: Dice rolls must be numbers between 1 and 6.")
            return

        print(f"\nAnalyzing {total_rolls} rolls...")

    except ValueError:
        print("\nError: Invalid input. Please enter only numbers separated by spaces.")
        return

    # --- Statistical Calculation ---
    # Count how many times each face (1-6) was observed
    observed_counts = [rolls.count(i) for i in range(1, 7)]
    
    # The expected count for each face in a fair die
    expected_count = total_rolls / 6.0
    
    # Important check: The Chi-Squared test is unreliable if expected counts are low
    if expected_count < 5:
        print("\nWARNING: The number of rolls is very small.")
        print("The statistical test may not be reliable with so little data.")
        print("For best results, you should have at least 30 rolls.")

    # Perform the Chi-Squared Goodness-of-Fit test
    # This compares our observed counts to the expected counts for a fair die
    chi2_stat, p_value = chisquare(f_obs=observed_counts)

    # --- Display Results ---
    print("\n--- Results ---")
    print(f"Observed Counts (1, 2, 3, 4, 5, 6): {observed_counts}")
    print(f"Chi-Squared Statistic: {chi2_stat:.4f}")
    print(f"P-value: {p_value:.4f}")
    
    # --- Conclusion ---
    alpha = 0.05  # Standard significance level
    print("\n--- Conclusion ---")
    if p_value < alpha:
        print(f"Since the p-value ({p_value:.4f}) is LESS than {alpha}, the result is statistically significant.")
        print("Conclusion: You have strong evidence that the die is NOT working properly (biased).")
    else:
        print(f"Since the p-value ({p_value:.4f}) is GREATER than or equal to {alpha}, the result is not statistically significant.")
        print("Conclusion: You do NOT have enough evidence to claim the die is biased. It is likely working properly.")

# Run the main function when the script is executed
if __name__ == "__main__":
    check_dice_fairness()
