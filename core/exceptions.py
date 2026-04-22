"""Domain-specific exception types."""


class CustomerNotFoundError(Exception):
    pass


class IntentClassificationError(Exception):
    pass


class EscalationRequiredError(Exception):
    pass
