import string 

def check_password(pwd):
    score = 0
    tips = []

    if len(pwd) >= 8:
        score += 1
    else:
        tips.append("use atleast 8 characters")
    if any(c.isupper() for c in pwd):
        score += 1
    else:
        tips.append("Add a lowercase letter")
    if any(c.islower() for c in pwd):
        score += 1 
    else:
        tips.append("add a digit")
    if any(c in string.punctuation for c in pwd):
        score += 1
    else:
        tips.append("add a special charecter")

    levels = {5:"strong", 4:"good",3:"medium"}
    return score, levels.get(score,"weak"), tips 

pwd = input("Enter password:") 
score, level, tips = check_password(pwd)
print("score:",score,"/5 ->",level)
for t in tips:
    print("-", t)                         
