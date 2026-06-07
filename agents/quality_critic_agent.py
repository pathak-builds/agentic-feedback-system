class QualityCriticAgent:

    def review(self, ticket):

        required_fields = [
            "source_id",
            "category",
            "priority",
            "description"
        ]

        for field in required_fields:
            if field not in ticket:
                return False

        return True