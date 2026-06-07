from agents.csv_reader_agent import CSVReaderAgent
from agents.classifier_agent import FeedbackClassifierAgent
from agents.bug_analysis_agent import BugAnalysisAgent
from agents.feature_extractor_agent import FeatureExtractorAgent
from agents.ticket_creator_agent import TicketCreatorAgent
from agents.quality_critic_agent import QualityCriticAgent

from utils.logger import log_processing
from utils.metrics import generate_metrics


reader = CSVReaderAgent()
classifier = FeedbackClassifierAgent()
bug_agent = BugAnalysisAgent()
feature_agent = FeatureExtractorAgent()
ticket_agent = TicketCreatorAgent()
critic = QualityCriticAgent()

reviews = reader.read_reviews()
emails = reader.read_emails()

bug_count = 0
feature_count = 0
praise_count = 0
spam_count = 0


for _, row in reviews.iterrows():

    text = row['review_text']

    category = classifier.classify(text)

    priority = "Low"
    technical_details = "None"

    if category == "Bug":
        analysis = bug_agent.analyze(text)
        priority = analysis['severity']
        technical_details = analysis['technical_details']
        bug_count += 1

    elif category == "Feature Request":
        analysis = feature_agent.extract(text)
        priority = "Medium"
        technical_details = analysis['feature_summary']
        feature_count += 1

    elif category == "Praise":
        praise_count += 1

    elif category == "Spam":
        spam_count += 1

    ticket = {
        "source_id": row['review_id'],
        "category": category,
        "priority": priority,
        "description": text,
        "technical_details": technical_details
    }

    if critic.review(ticket):
        ticket_agent.create_ticket(ticket)

    log_processing(ticket)


for _, row in emails.iterrows():

    text = row['body']

    category = classifier.classify(text)

    priority = row['priority']
    technical_details = "None"

    if category == "Bug":
        analysis = bug_agent.analyze(text)
        technical_details = analysis['technical_details']
print("Processing Completed Successfully")