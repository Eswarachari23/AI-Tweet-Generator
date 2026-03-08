import random

nike_tweets = [
"Push beyond your limits. #JustDoIt",
"Every step makes you stronger.",
"Train today. Win tomorrow.",
"Your only limit is you.",
"Greatness starts with effort.",
"Run fast. Dream big.",
"Victory loves preparation.",
"Stronger every day.",
"Believe in your power.",
"Keep moving forward."
]

starbucks_tweets = [
"Start your day with a perfect brew ☕",
"Coffee first. Everything else later.",
"Sip happiness with Starbucks.",
"Moments taste better with coffee.",
"Your daily coffee ritual.",
"Life begins after coffee.",
"Fresh brew, fresh mood.",
"Relax and sip.",
"Coffee connects people.",
"Good vibes and great coffee."
]

brand = input("Enter Brand Name: ")

if brand.lower() == "nike":
    tweets = random.sample(nike_tweets,10)
elif brand.lower() == "starbucks":
    tweets = random.sample(starbucks_tweets,10)
else:
    tweets = ["Brand not available"]

print("\nGenerated Tweets:\n")

for t in tweets:
    print("-",t)