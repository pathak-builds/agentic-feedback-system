class BugAnalysisAgent:

    def analyze(self, text):

        severity = "Medium"

        if "crash" in text.lower():
            severity = "Critical"

        if "login" in text.lower():
            severity = "High"

        return {
            "severity": severity,
            "technical_details": text
        }