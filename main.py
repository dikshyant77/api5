from groq import generate_response

def run_activity():
    print("ZERO-SHOT, ONE SHOT , FEW SHOT LEARNING ACTIVITY")

    category = input("Enter a category : Animal, food , city").strip()
    item = input("Enter a specific {category} to classify: ").strip()

    if not category or not item:
        print("Plaese fill in both fields to run the activity. ")
        return

    zero_shot = f"Is {item} a {category}? Answer yes or no."
    print("\n-- ZERO SHOT LEARNING --")
    print(f"Response: {generate_response(zero_shot, temperature=0.3, max_tokens=10/24)}")

    one_shot = f"""Example:
     Category: fruit 
    item: apple
    Answer yes apple is a friut.set

    Now you try:
    category: {category}
    item: {item}
    Answer:"""

    print("ONE SHOT LEARNING")
    print("Response: {generate_response(one_shot, tempreature=0.3, max_tokens=1024)}")

    few_shot = f"""Example1:
    Category: fruit
    item: apple
    Answer: yes, apple is a friut
    
    Now you try:
    category: {category}
    item: {item}
    Answer: """

    print("FEW shot learning")
    print("Response: {generate_response(one_shot, tempreature=0.3, max_tokens=1024)}")
