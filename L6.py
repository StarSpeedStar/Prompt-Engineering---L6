from genai import generate_response
import config

def get_essay_details():
    print("\n === AI Writing Assistant === \n")
    topic = input("Whats the topic of your essay?").strip()
    essay_type = input("what type of essay are you writing?").strip()
    lengths = ["300 words", "900 words", "1200 words", "2000 words"]
    print("Select essay word count: ")
    for i, l in enumerate(lengths,1):
        print(f"{i}) {l}")
    try:
        idx = int(input("> ").strip())
        length = lengths[idx - 1] if 1 <= idx <= len(lengths) else "300 words"
    except ValueError:
        length = "300 words"
    target_audience = input("Target audience (e.g., Teachers, High School Students): ").strip()
    return {"topic": topic, "essay_type": essay_type, "length": length, "target_audience": target_audience}

def generate_essay_content(details):
    try:
        temp = float(input("Enter temperature(0.1 structured, 0.7 creative): ").strip())
        if not (0.0 <= temp <= 1.0): raise ValueError
    except ValueError:
        print("Invalid temperature. Using 0.3.")
        temp = 0.3
    intro_p = f"Write an introduction for an {details['essay_type']}"
    intro = generate_response(intro_p, temperature=temp,  max_token = 1024)
    print("generated introduction")
    print(intro)

    print("\n Would you like the body written as a full draft or step-by-step?")
    print("1) Full Draft \n 2) Step-by-step")
    choice = input("> ").strip()
    if choice == "1":
        body_p = f"write a full body for an essay on {details['topic']} with the stance of {details['target_audience']}."
        body = generate_response(body_p, temperature=temp, max_token=1024)
        print("\n ======= generated full body =======\n")
        print(body)
    else:
        step_p = f"Write step-by-step arguments for an essay on {details['topic']}. Provide evidence and reasoning."
        body_step = generate_response(step_p, temperature=temp, max_token=1024)
        print("\ngenerate step-by-step body\n")
        print(body_step)
        concl_p = f"Write a conclusion for an {details['essay_type']} essay about {details['topic']} with the stance of {details['target_audience']}."
        concl = generate_response(concl_p, temperature=temp, max_token=1024)
        print("\n === Generated conclusion === \n")
        print(concl)
def feedback_and_refinement():
    try:
        rating = int(input("\n Rate satisfaction (1-5): ").strip())
        if rating < 1 or rating > 5: raise ValueError
    except ValueError:
        print("Invalid Rating. Using 3 as default")
        rating = 3
    if rating != 5:
        feedback = input("Provide feedback (tone,structure,etc.):").strip()
        print(f"\n Thank You for your feedback:{feedback}")
    else:
        print("\n Thank you! The essay looks wonderful!")

def run_activity():
    print("\n Welcome to Breezy AI Writing Assistant!")
    details = get_essay_details()
    if not details["topic"] or not details["essay_type"]:
        print("Please provide at least a topic ang essay type to continue.")
        return
    generate_essay_content(details)
    feedback_and_refinement()

if __name__ == "__main__":
    run_activity()    