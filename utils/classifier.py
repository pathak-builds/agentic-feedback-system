import re


def classify_feedback(text):
    text = text.lower()

    bug_keywords = [
        "crash",
        "bug",
        "error",
        "issue",
        "not working",
        "cannot",
        "failed",
        "login"
    ]

    feature_keywords = [
        "please add",
        "feature",
        "would love",
        "suggestion",
        "integration",
        "dark mode"
    ]

    praise_keywords = [
        "amazing",
        "great",
        "love",
        "perfect",
        "awesome"
    ]

    spam_keywords = [
        "buy crypto",
        "click here",
        "free money"
    ]

    if any(word in text for word in spam_keywords):
        return "Spam"

    if any(word in text for word in bug_keywords):
        return "Bug"

    if any(word in text for word in feature_keywords):
        return "Feature Request"

    if any(word in text for word in praise_keywords):
        return "Praise"

    return "Complaint"