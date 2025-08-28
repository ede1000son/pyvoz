class AudioRecognitionError(Exception):
    """
    Custom exception raised when audio cannot be understood.
    """

    pass


class ServiceRequestError(Exception):
    """
    Custom exception raised when a request to an external service fails.
    """

    pass
