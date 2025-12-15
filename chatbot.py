import nltk
import spacy
from textblob import TextBlob
import random
import re
from datetime import datetime
import json

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Load spaCy model
try:
    nlp = spacy.load('en_core_web_sm')
except:
    print("Please run: python -m spacy download en_core_web_sm")
    exit()

# ============================================
# CHATBOT CLASS
# ============================================
class SmartChatbot:
    def __init__(self):
        self.name = "ChatBot Pro"
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
        # Knowledge base
        self.knowledge_base = {
            'greeting': {
                'patterns': ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good evening', 'sup', 'what\'s up'],
                'responses': [
                    "Hello! How can I help you today?",
                    "Hi there! What can I do for you?",
                    "Hey! I'm here to assist you. What do you need?",
                    "Greetings! How may I assist you today?"
                ]
            },
            'farewell': {
                'patterns': ['bye', 'goodbye', 'see you', 'later', 'exit', 'quit', 'close'],
                'responses': [
                    "Goodbye! Have a great day!",
                    "See you later! Take care!",
                    "Bye! Feel free to come back anytime!",
                    "Take care! Happy to help anytime!"
                ]
            },
            'thanks': {
                'patterns': ['thanks', 'thank you', 'appreciate', 'grateful'],
                'responses': [
                    "You're welcome! Happy to help!",
                    "No problem! Anytime!",
                    "Glad I could assist you!",
                    "You're very welcome!"
                ]
            },
            'name': {
                'patterns': ['your name', 'who are you', 'what are you called'],
                'responses': [
                    f"I'm {self.name}, your AI assistant!",
                    f"My name is {self.name}. I'm here to help you!",
                    f"You can call me {self.name}!"
                ]
            },
            'weather': {
                'patterns': ['weather', 'temperature', 'forecast', 'raining', 'sunny'],
                'responses': [
                    "I don't have real-time weather data, but I suggest checking a weather app!",
                    "For accurate weather information, try weather.com or your local forecast.",
                    "I can't check the weather right now, but I recommend looking outside or checking online!"
                ]
            },
            'time': {
                'patterns': ['time', 'what time', 'current time', 'clock'],
                'responses': [f"The current time is {datetime.now().strftime('%I:%M %p')}"]
            },
            'date': {
                'patterns': ['date', 'today', 'what day', 'current date'],
                'responses': [f"Today is {datetime.now().strftime('%B %d, %Y (%A)')}"]
            },
            'help': {
                'patterns': ['help', 'what can you do', 'capabilities', 'features'],
                'responses': [
                    """I can help you with:
- General conversations
- Answer questions about time and date
- Perform calculations
- Sentiment analysis
- Entity recognition (names, places, organizations)
- Text processing and analysis
- And much more! Just ask me anything!"""
                ]
            },
            'joke': {
                'patterns': ['joke', 'funny', 'make me laugh', 'humor'],
                'responses': [
                    "Why don't scientists trust atoms? Because they make up everything!",
                    "Why did the programmer quit his job? Because he didn't get arrays!",
                    "What do you call a fake noodle? An impasta!",
                    "Why do programmers prefer dark mode? Because light attracts bugs!"
                ]
            },
            'age': {
                'patterns': ['how old', 'your age', 'age'],
                'responses': [
                    "I'm timeless! I was created recently but I'm always learning.",
                    "Age is just a number for AI! I'm as young as my latest update.",
                    "I don't age like humans do. I just get smarter!"
                ]
            },
            'creator': {
                'patterns': ['who created you', 'who made you', 'your creator', 'developer'],
                'responses': [
                    "I was created as part of an internship project using Python and NLP!",
                    "I'm a project built with NLTK and spaCy for natural language processing!",
                    "A talented developer created me using NLP libraries!"
                ]
            }
        }
        
        print(f"✓ {self.name} initialized successfully!")
    
    def preprocess_text(self, text):
        """Preprocess the input text"""
        # Convert to lowercase
        text = text.lower()
        # Tokenize
        tokens = word_tokenize(text)
        # Remove stopwords and lemmatize
        tokens = [self.lemmatizer.lemmatize(word) for word in tokens 
                 if word.isalnum() and word not in self.stop_words]
        return tokens
    
    def calculate_similarity(self, user_tokens, pattern):
        """Calculate similarity between user input and pattern"""
        pattern_tokens = word_tokenize(pattern.lower())
        matches = sum(1 for token in user_tokens if token in pattern_tokens)
        return matches / len(pattern_tokens) if pattern_tokens else 0
    
    def get_intent(self, user_input):
        """Identify the intent of user input"""
        user_tokens = self.preprocess_text(user_input)
        
        best_intent = None
        best_score = 0
        
        for intent, data in self.knowledge_base.items():
            for pattern in data['patterns']:
                score = self.calculate_similarity(user_tokens, pattern)
                if score > best_score:
                    best_score = score
                    best_intent = intent
        
        # Threshold for intent matching
        if best_score > 0.3:
            return best_intent
        return None
    
    def analyze_sentiment(self, text):
        """Analyze sentiment of the text"""
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        if polarity > 0.1:
            return "positive 😊"
        elif polarity < -0.1:
            return "negative 😔"
        else:
            return "neutral 😐"
    
    def extract_entities(self, text):
        """Extract named entities using spaCy"""
        doc = nlp(text)
        entities = []
        
        for ent in doc.ents:
            entities.append({
                'text': ent.text,
                'label': ent.label_
            })
        
        return entities
    
    def calculate(self, expression):
        """Safely evaluate mathematical expressions"""
        try:
            # Remove any non-mathematical characters
            expression = re.sub(r'[^0-9+\-*/().\s]', '', expression)
            result = eval(expression)
            return f"The answer is: {result}"
        except:
            return "I couldn't calculate that. Please use format like: calculate 5 + 3"
    
    def get_response(self, user_input):
        """Generate response based on user input"""
        user_input_lower = user_input.lower()
        
        # Check for calculation request
        if 'calculate' in user_input_lower or 'math' in user_input_lower:
            expression = re.sub(r'calculate|math|what is|equals?', '', user_input_lower).strip()
            return self.calculate(expression)
        
        # Check for sentiment analysis request
        if 'sentiment' in user_input_lower or 'analyze' in user_input_lower:
            text_to_analyze = re.sub(r'sentiment|analyze|of|the|text|:', '', user_input_lower).strip()
            if text_to_analyze:
                sentiment = self.analyze_sentiment(text_to_analyze)
                return f"The sentiment is: {sentiment}"
            return "Please provide text to analyze. Example: 'analyze sentiment of: I love this!'"
        
        # Check for entity extraction request
        if 'entities' in user_input_lower or 'extract' in user_input_lower:
            text_to_process = re.sub(r'entities|extract|from|:', '', user_input).strip()
            if text_to_process:
                entities = self.extract_entities(text_to_process)
                if entities:
                    result = "I found these entities:\n"
                    for ent in entities:
                        result += f"- {ent['text']} ({ent['label']})\n"
                    return result
                return "No entities found in the text."
            return "Please provide text to extract entities. Example: 'extract entities from: Apple Inc. is in California'"
        
        # Get intent and respond
        intent = self.get_intent(user_input)
        
        if intent:
            responses = self.knowledge_base[intent]['responses']
            return random.choice(responses)
        
        # If no intent matched, use NLP to generate a response
        return self.generate_generic_response(user_input)
    
    def generate_generic_response(self, user_input):
        """Generate a generic response when no specific intent is matched"""
        # Analyze sentiment
        sentiment = self.analyze_sentiment(user_input)
        
        # Extract entities
        entities = self.extract_entities(user_input)
        
        responses = [
            "That's interesting! Tell me more.",
            "I understand. Can you elaborate?",
            "Hmm, let me think about that...",
            "I see what you mean!",
            "That's a good point. What else would you like to know?"
        ]
        
        if entities:
            entity_text = ", ".join([ent['text'] for ent in entities[:2]])
            return f"I noticed you mentioned {entity_text}. {random.choice(responses)}"
        
        return random.choice(responses)
    
    def chat(self):
        """Main chat loop"""
        print("\n" + "="*60)
        print(f"  {self.name} - AI Chatbot with NLP")
        print("="*60)
        print("\nHello! I'm your AI assistant. Type 'help' to see what I can do.")
        print("Type 'bye' or 'exit' to end the conversation.\n")
        
        conversation_history = []
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                # Store conversation
                conversation_history.append({
                    'user': user_input,
                    'timestamp': datetime.now().isoformat()
                })
                
                # Check for exit
                if user_input.lower() in ['bye', 'goodbye', 'exit', 'quit', 'close']:
                    response = random.choice(self.knowledge_base['farewell']['responses'])
                    print(f"\n{self.name}: {response}\n")
                    
                    # Save conversation history
                    self.save_conversation(conversation_history)
                    break
                
                # Get response
                response = self.get_response(user_input)
                print(f"\n{self.name}: {response}\n")
                
                # Store bot response
                conversation_history[-1]['bot'] = response
                
            except KeyboardInterrupt:
                print("\n\nChat interrupted. Goodbye!")
                self.save_conversation(conversation_history)
                break
            except Exception as e:
                print(f"\nError: {e}")
                print("Let's try that again!\n")
    
    def save_conversation(self, history):
        """Save conversation history to file"""
        filename = f"conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(history, f, indent=2)
        print(f"\n✓ Conversation saved to: {filename}")

# ============================================
# DEMO MODE
# ============================================
def demo_mode():
    """Run a demo showcasing chatbot capabilities"""
    print("\n" + "="*60)
    print("  CHATBOT DEMO MODE")
    print("="*60)
    
    bot = SmartChatbot()
    
    demo_inputs = [
        "Hello! How are you?",
        "What's your name?",
        "What can you do?",
        "Calculate 25 * 4 + 10",
        "Analyze sentiment of: I absolutely love this amazing product!",
        "Extract entities from: Google CEO Sundar Pichai visited India last month",
        "Tell me a joke",
        "What time is it?",
        "Thanks for your help!",
        "Goodbye"
    ]
    
    print("\nRunning demo conversation...\n")
    
    for user_input in demo_inputs:
        print(f"You: {user_input}")
        response = bot.get_response(user_input)
        print(f"{bot.name}: {response}\n")
        
        if user_input.lower() in ['goodbye', 'bye']:
            break
    
    print("="*60)
    print("Demo completed!")
    print("="*60)

# ============================================
# MAIN EXECUTION
# ============================================
def main():
    print("\n" + "="*60)
    print("  AI CHATBOT WITH NLP - TASK 3")
    print("="*60)
    print("\nChoose mode:")
    print("1. Chat Mode (Interactive)")
    print("2. Demo Mode (Automated demonstration)")
    
    choice = input("\nEnter your choice (1 or 2): ").strip()
    
    if choice == '2':
        demo_mode()
    else:
        bot = SmartChatbot()
        bot.chat()
    
    print("\n" + "="*60)
    print("  TASK 3 COMPLETED!")
    print("="*60)
    print("\n✓ Chatbot script created")
    print("✓ NLP features implemented:")
    print("  - Intent recognition")
    print("  - Sentiment analysis")
    print("  - Entity extraction")
    print("  - Mathematical calculations")
    print("  - Conversation history")
    print("\nThank you for using the chatbot!\n")

if __name__ == "__main__":
    main()