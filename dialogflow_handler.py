"""
Dialogflow Integration Module
Handles NLP processing and intent detection using Google Dialogflow
"""

import os
from google.cloud import dialogflow_v2 as dialogflow
from google.api_core.exceptions import GoogleAPIError

class DialogflowHandler:
    """
    Handler for Dialogflow ES/CX integration
    Manages session-based conversations and intent detection
    """

    def __init__(self):
        """Initialize Dialogflow client"""
        # Set up credentials from environment variable
        # export GOOGLE_APPLICATION_CREDENTIALS="path/to/credentials.json"

        self.project_id = os.environ.get('DIALOGFLOW_PROJECT_ID', 'your-project-id')
        self.language_code = 'en-US'

        try:
            self.session_client = dialogflow.SessionsClient()
            print(f"âœ“ Dialogflow initialized for project: {self.project_id}")
        except Exception as e:
            print(f"âœ— Error initializing Dialogflow: {str(e)}")
            self.session_client = None

    def detect_intent(self, session_id, text, parameters=None):
        """
        Send text to Dialogflow and get response

        Args:
            session_id (str): Unique session identifier
            text (str): User's message
            parameters (dict): Optional parameters to pass

        Returns:
            QueryResult: Dialogflow response with intent and fulfillment
        """
        if not self.session_client:
            raise Exception("Dialogflow client not initialized")

        try:
            # Create session path
            session = self.session_client.session_path(self.project_id, session_id)

            # Create text input
            text_input = dialogflow.TextInput(text=text, language_code=self.language_code)
            query_input = dialogflow.QueryInput(text=text_input)

            # Add parameters if provided
            query_params = None
            if parameters:
                query_params = dialogflow.QueryParameters(parameters=parameters)

            # Detect intent
            request = {
                'session': session,
                'query_input': query_input
            }

            if query_params:
                request['query_params'] = query_params

            response = self.session_client.detect_intent(request=request)

            return response.query_result

        except GoogleAPIError as e:
            print(f"Dialogflow API error: {str(e)}")
            raise
        except Exception as e:
            print(f"Error detecting intent: {str(e)}")
            raise

    def extract_entities(self, query_result):
        """
        Extract entities from Dialogflow response

        Args:
            query_result: Dialogflow QueryResult object

        Returns:
            dict: Dictionary of extracted parameters/entities
        """
        parameters = {}

        for key, value in query_result.parameters.items():
            # Convert proto value to Python type
            if hasattr(value, 'string_value'):
                parameters[key] = value.string_value
            elif hasattr(value, 'number_value'):
                parameters[key] = value.number_value
            elif hasattr(value, 'bool_value'):
                parameters[key] = value.bool_value
            else:
                parameters[key] = str(value)

        return parameters

    def get_intent_name(self, query_result):
        """
        Get the detected intent name

        Args:
            query_result: Dialogflow QueryResult object

        Returns:
            str: Intent display name
        """
        return query_result.intent.display_name

    def get_confidence(self, query_result):
        """
        Get the intent detection confidence score

        Args:
            query_result: Dialogflow QueryResult object

        Returns:
            float: Confidence score (0-1)
        """
        return query_result.intent_detection_confidence

    def format_response(self, query_result):
        """
        Format Dialogflow response for frontend

        Args:
            query_result: Dialogflow QueryResult object

        Returns:
            dict: Formatted response
        """
        return {
            'text': query_result.fulfillment_text,
            'intent': self.get_intent_name(query_result),
            'confidence': self.get_confidence(query_result),
            'parameters': self.extract_entities(query_result),
            'all_required_params_present': query_result.all_required_params_present
        }

# Example usage
if __name__ == '__main__':
    # Test the Dialogflow handler
    handler = DialogflowHandler()

    # Example conversation
    session_id = 'test-session-123'

    test_messages = [
        "Hello",
        "I want to book an appointment",
        "Dr. Smith please",
        "Tomorrow at 2pm",
        "My name is John Doe"
    ]

    print("\nTesting Dialogflow Integration:")
    print("=" * 50)

    for message in test_messages:
        print(f"\nUser: {message}")

        try:
            result = handler.detect_intent(session_id, message)
            formatted = handler.format_response(result)

            print(f"Bot: {formatted['text']}")
            print(f"Intent: {formatted['intent']} (confidence: {formatted['confidence']:.2f})")
            print(f"Parameters: {formatted['parameters']}")

        except Exception as e:
            print(f"Error: {str(e)}")