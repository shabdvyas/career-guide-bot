#!/usr/bin/env python3
"""Career Guide Bot - suggests careers from your interests and gives a first-steps roadmap."""
CAREERS = {
    "technology": [("AI Engineer", "Build chatbots, agents and smart tools with Python and machine learning."),
                   ("Web Developer", "Build websites and web apps with HTML, CSS, JavaScript and Python."),
                   ("Game Developer", "Design and code games for computers and phones.")],
    "art": [("Graphic Designer", "Create posters, logos and visuals for brands."),
            ("Animator", "Bring characters and stories to life with animation."),
            ("Video Editor", "Edit videos, reels and films for creators and studios.")],
    "science": [("Doctor", "Study medicine and help people stay healthy."),
                ("Data Scientist", "Find patterns in data to answer real questions."),
                ("Engineer", "Design machines, bridges, software or electronics.")],
    "business": [("Entrepreneur", "Start your own business around a problem you can solve."),
                 ("Digital Marketer", "Help brands reach people through social media and ads."),
                 ("Chartered Accountant", "Manage money, taxes and accounts for people and companies.")],
    "sports": [("Professional Athlete", "Train and compete in the sport you love."),
               ("Sports Coach", "Teach and train the next generation of players."),
               ("Physiotherapist", "Help athletes recover from injuries and stay fit.")],
}
ROADMAP = [
    "1. Learn the basics - free videos, books and small projects.",
    "2. Build 3-5 small projects and share them (GitHub or a portfolio).",
    "3. Find a mentor or a community online and ask questions.",
    "4. Practise interview and communication skills.",
    "5. Apply for internships or freelance work to get real experience.",
]

def main():
    print("=== Career Guide Bot ===")
    print("Tell me what you love and I'll suggest careers. Interests: technology, art, science, business, sports")
    print("Type 'quit' at any prompt to exit.\n")
    try:
        while True:
            interest = input("What interests you most? ").strip().lower()
            if interest in ("quit", "exit", "bye"):
                print("Your future is bright - go build it!")
                break
            if interest not in CAREERS:
                print(f"Please pick one of: {', '.join(CAREERS)}.")
                continue
            print(f"\nCareers in {interest}:")
            for i, (name, desc) in enumerate(CAREERS[interest], 1):
                print(f"  {i}. {name} - {desc}")
            print("\nYour first-steps roadmap:")
            for step in ROADMAP:
                print(f"  {step}")
            again = input("\nExplore another interest? (yes/no): ").strip().lower()
            if again not in ("yes", "y"):
                print("Your future is bright - go build it!")
                break
    except (EOFError, KeyboardInterrupt):
        print("\nYour future is bright!")

if __name__ == "__main__":
    main()
