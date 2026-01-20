event_conditions = [is_heads_or_tails, is_heads, is_tails, is_neither]

for event_condition in event_conditions:
    print(f"Event Condition: {event_condition.__name__}")
    
    event = get_matching_event(event_condition, sample_space)
    print(f'Event: {event}\n')


def is_heads_or_tails(event):
    return event in ['heads', 'tails']

def is_heads(event):
    return event == 'heads'

def is_tails(event):
    return event == 'tails'

def is_neither(event):
    return event not in ['heads', 'tails']


def get_matching_event(event_condition, sample_space):
    return [event for event in sample_space if event_condition(event)]

Event Condition: is_tails
Event: ['tails']


