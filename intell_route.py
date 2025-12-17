import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import random # for simulating human review
import time # for simulating processing time
from queue import PriorityQueue # for prioritizing tasks

# --- 1. Request Classification (Machine Learning Model) ---

def train_classification_model():
    """Trains a simple model to classify requests as 'Urgent' or 'Routine'."""
    # In a real scenario, you'd use a large, labeled dataset of past requests.
    # For this example, we create a dummy dataset.
    data = {
        'text_snippet': [
            'Need budget approval immediately for critical vendor',
            'Routine expense report for travel last week',
            'System outage impacting all users, urgent approval needed',
            'Request for new office supplies, standard procedure',
            'High-priority client request needs immediate attention',
            'Monthly software license renewal, due next month'
        ],
        'priority': ['Urgent', 'Routine', 'Urgent', 'Routine', 'Urgent', 'Routine']
    }
    df = pd.DataFrame(data)
   
    # Simple feature extraction (e.g., word count, keywords) - A real system would use NLP
    df['is_urgent_keyword'] = df['text_snippet'].apply(lambda x: 1 if any(word in x.lower() for word in ['urgent', 'immediately', 'critical', 'high-priority', 'outage']) else 0)
    X = df[['is_urgent_keyword']]
    y = df['priority']
   
    model = RandomForestClassifier()
    model.fit(X, y)
    return model

def classify_request(request_data, model):
    """Classifies an incoming request using the trained model."""
    # Preprocess the new request the same way as training data
    is_urgent_keyword = 1 if any(word in request_data['description'].lower() for word in ['urgent', 'immediately', 'critical', 'high-priority', 'outage']) else 0
    prediction = model.predict([[is_urgent_keyword]])
    request_data['priority'] = prediction[0]
    print(f"-> Classified request as: {request_data['priority']}")
    return request_data

# --- 2. Automated vs. Human Review Logic ---

def automated_review(request_data):
    """Automates simple, low-risk approvals."""
    # Example rule: Routine requests under a certain value are auto-approved
    if request_data['priority'] == 'Routine' and request_data['amount'] <= 1000:
        request_data['status'] = 'Auto-Approved'
        print(f"-> Request {request_data['id']} AUTO-APPROVED.")
        return True
    return False

def human_review_needed(request_data):
    """Determines if a request needs human intervention."""
    # Urgent requests or high-value routine requests require human review
    return request_data['priority'] == 'Urgent' or request_data['amount'] > 1000

# --- 3. Prioritized Task Queue ---

# Use a priority queue for managing tasks (lower number = higher priority)
# Python's PriorityQueue sorts by the first element of a tuple
# 'Urgent' maps to 1, 'Routine' maps to 2

priority_map = {'Urgent': 1, 'Routine': 2}
request_queue = PriorityQueue()

def submit_request(request_data, model):
    """Processes and adds a new request to the priority queue."""
    request_data = classify_request(request_data, model)
    if not automated_review(request_data):
        if human_review_needed(request_data):
            priority_value = priority_map[request_data['priority']]
            # Push a tuple (priority_value, timestamp, request_data) to the queue
            # Timestamp helps order requests of the same priority by arrival time
            request_queue.put((priority_value, time.time(), request_data))
            print(f"-> Request {request_data['id']} added to human review queue (Priority: {request_data['priority']}).")
        else:
            # Should not happen with the current logic, but handles other cases
            print(f"-> Request {request_data['id']} awaiting complex logic handling.")

def process_next_review_item():
    """Simulates the human reviewer fetching the highest priority task."""
    if not request_queue.empty():
        # Get the highest priority item
        _, _, request_data = request_queue.get()
        print(f"\n--- Human Reviewer Action ---")
        print(f"Reviewing Request ID: {request_data['id']} | Priority: {request_data['priority']} | Amount: ${request_data['amount']}")
        # Simulate human decision
        decision = random.choice(['Approved', 'Rejected'])
        request_data['status'] = decision
        print(f"-> Human decision: {decision}")
        return request_data
    else:
        print("\nNo requests in the queue for human review.")
        return None

# --- Main Execution Example ---

if __name__ == '__main__':
    # 1. Train the model initially
    print("Training the classification model...")
    model = train_classification_model()
    print("Model trained.")

    # 2. Simulate incoming requests
    requests_to_process = [
        {'id': 'R001', 'description': 'Routine expense report for team lunch', 'amount': 200},
        {'id': 'U001', 'description': 'URGENT: Server purchase needed immediately', 'amount': 5000},
        {'id': 'R002', 'description': 'New laptop purchase for employee', 'amount': 1500},
        {'id': 'U002', 'description': 'Critical software license renewal required today', 'amount': 3000}
    ]

    print("\n--- Submitting Requests ---")
    for req in requests_to_process:
        submit_request(req, model)
        time.sleep(0.1) # Add a small delay for timestamp differences

    # 3. Process requests from the priority queue (simulating reviewer actions)
    print("\n--- Processing Review Queue ---")
    for _ in range(request_queue.qsize()):
        process_next_review_item()
