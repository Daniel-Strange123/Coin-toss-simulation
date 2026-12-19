
# A simulation modelling the proability of getting either an heads or a tail during a coin toss
import random
#Genearating 1 and 10
# 1 represents heads and 0 represents tail
def generate_numbers():
    N = [1,0]
    generated = []
    for i in range(100):
        generated.append(random.choice(N))
    return generated

    
trials = 10000
heads = 0
tails = 0


for trial in range(trials):
    generated = generate_numbers()


heads += generated.count(1)
tails += generated.count(0)
total = heads + tails

print(f"Out of {trials} trials, {heads} heads were found ")  
print(f"Out of {trials} trials, {tails} tails were found ")  
print("Probability of heads:", heads/total * 100, '%')
print("Probability of heads:", heads/trials * 100)
print("Probability of tails:", tails/total * 100, '%') 
print("Probability of tails:", tails/trials * 100)



