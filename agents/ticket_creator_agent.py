import pandas as pd
import os


class TicketCreatorAgent:

    def create_ticket(self, ticket_data):

        file_path = "output/generated_tickets.csv"

        df = pd.DataFrame([ticket_data])

        if os.path.exists(file_path):
            df.to_csv(file_path, mode='a', header=False, index=False)
        else:
            df.to_csv(file_path, index=False)