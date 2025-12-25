def ticket_assignment_policy(ticket):
    if ticket['priority'] == 'High' and ticket['sla_hours'] <= 3:
        return "Senior Engineering Team", "Critical ticket with tight SLA"

    if ticket['team_workload'] > 75:
        return "Load Balancing Team", "Primary team overloaded"

    return "Standard Support Team", "Normal priority and workload"
