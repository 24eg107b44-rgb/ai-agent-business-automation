from policies import ticket_assignment_policy

class OperationsAIAgent:
    def process_ticket(self, ticket):
        team, reason = ticket_assignment_policy(ticket)
        return {
            "assigned_team": team,
            "reason": reason
        }
