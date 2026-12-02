# CONVERSATION WITH STRINGS
print("=== BUDDY THE ROBOT SAYS HELLO ===")

# ---------- PART 1: store three sentences ----------
sentence1 = "Hi! My name is Buddy."
sentence2 = "I am 5 years old."
sentence3 = "I am in Grade 3 at Robot School."

# ---------- PART 2: join them into one message ----------
conversation = sentence1 + " " + sentence2 + " " + sentence3
print(conversation)

# ---------- PART 3: measure and decorate ----------
message_length = len(conversation)
print("My message has", message_length, "characters.")
print("*" * 20)
