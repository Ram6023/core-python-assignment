# feedback_analysis.py

def positive_feedback_percentage(ratings):
    """Calculate the percentage of positive feedback (ratings 4 or 5)."""
    if not ratings:
        return "No ratings available."

    positive = len([r for r in ratings if r >= 4])
    percentage = (positive / len(ratings)) * 100
    return f"Positive Feedback: {round(percentage, 2)}%"


# Example
if __name__ == "__main__":
    ratings = [5, 4, 3, 5, 2, 4, 1, 5]
    print(positive_feedback_percentage(ratings))
