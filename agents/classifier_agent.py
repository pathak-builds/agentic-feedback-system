from utils.classifier import classify_feedback


class FeedbackClassifierAgent:

    def classify(self, text):
        return classify_feedback(text)