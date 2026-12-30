import requests
import matplotlib.pyplot as plt

r=requests.get("http://localhost:8000/scores")
scores=r.json()["scores"]

print("Average scores for each student:\n")
for i in scores:
    average=0
    SUM=0
    count=0
    for j in ["math", "science", "english"]:
        if i[j] is None:#i just added this because of the condition where the marks can be None
            continue
        if i[j]>100 or i[j]<0:
            print(f"{i['name']}: Invalid score for {j}")#i just added this because of the condition to check the marks is between 0 and 100
            continue
        else:
            SUM+=i[j]
            count+=1
    if count > 0 :
        average=SUM/count
        print(f"{i['name']}: {average}")
    else:
        print(f"{i['name']}: No valid scores available")


print("\nAverage scores for each subject:\n")
subject_averages={}
for i in ["math", "science", "english"]:
    total=0
    count=0
    for j in scores:
        if j[i] is None:
            continue
        if j[i]>100 or j[i]<0:
            continue
        else:
            total+=j[i]
            count+=1
    if count > 0 :
        average=total/count
        print(f"{i}: {average}")
        subject_averages[i] = average
    else:
        print(f"{i}: No valid scores available")

plt.figure(figsize=(10, 6))
subjects = list(subject_averages.keys())
averages = list(subject_averages.values())
plt.bar(subjects, averages)
plt.xlabel("Subjects")
plt.ylabel("Average Scores")
plt.title("Average Scores for Each Subject")
plt.ylim(0, 100)
plt.savefig("average_scores.png")
plt.show()
