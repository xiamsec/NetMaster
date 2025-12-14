import random

questions = [
 ("192.168.1.0/26 usable hosts?", "62"),
 ("255.255.255.240 CIDR?", "/28"),
 ("Block size of /27?", "32")
]

q = random.choice(questions)
print("Question:", q[0])
input("Your answer: ")
print("Correct:", q[1])
