"""
Controlled Corpus for Testing Retrieval Quality
Small, well-defined dataset with known relevant passages for each query
"""

# A small controlled corpus for testing retrieval.
# These are illustrative passages, not medical advice.

passages = [
    {
        "chunk_id": "p1",
        "page": 1,
        "text": "Malaria is transmitted to humans through the bites of infected female Anopheles mosquitoes."
    },
    {
        "chunk_id": "p2",
        "page": 2,
        "text": "Malaria is caused by Plasmodium parasites, which are transmitted between humans and mosquitoes."
    },
    {
        "chunk_id": "p3",
        "page": 3,
        "text": "Insecticide-treated mosquito nets help prevent malaria by reducing contact with infected mosquitoes."
    },
    {
        "chunk_id": "p4",
        "page": 4,
        "text": "Common symptoms of malaria include fever, headache, chills, and fatigue."
    },
    {
        "chunk_id": "p5",
        "page": 5,
        "text": "The human immune system helps the body recognize and fight infections."
    },
    {
        "chunk_id": "p6",
        "page": 6,
        "text": "Regular physical activity can improve cardiovascular fitness and general wellbeing."
    },
    {
        "chunk_id": "p7",
        "page": 7,
        "text": "Early diagnosis and appropriate treatment are important in managing malaria."
    },
    {
        "chunk_id": "p8",
        "page": 8,
        "text": "Female Anopheles mosquitoes can spread Plasmodium parasites when they bite humans."
    }
]

# Each question has one or more known relevant passage IDs.
evaluation_questions = [
    {
        "question": "How do people get malaria?",
        "relevant_ids": ["p1", "p8"]
    },
    {
        "question": "Which parasite causes malaria?",
        "relevant_ids": ["p2"]
    },
    {
        "question": "How can mosquito bites be prevented?",
        "relevant_ids": ["p3"]
    },
    {
        "question": "What are common signs of malaria?",
        "relevant_ids": ["p4"]
    },
    {
        "question": "Why is early malaria diagnosis important?",
        "relevant_ids": ["p7"]
    }
]
