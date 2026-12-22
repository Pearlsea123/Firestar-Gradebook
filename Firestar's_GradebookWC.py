#=================================================== Firestar's Gradebook ==================================================================
print("=================================================== Firestar's Gradebook ==================================================================")
print("MEME DISCLAMER: Jayfeather: Lets play hide an seek! Alderheart: Sure, Jayfeather: I hide and you seek professional help! Alederheart: (Momentarily disoriented) HEEEE HEE I love wc memes too")
Student_Scores= {"Leafpool":99, "Ivypool":86, "Squirrelpaw": 79, "Bluestar": 98, "Tawnypelt": 101, "SNOWKIT": 9.9}
total_score= 0
for score in Student_Scores.values():
    total_score += score
average= total_score/len(Student_Scores)
print("The average of all the students in The Fourtrees test is... ", average)

highest_score= max(Student_Scores.values())
lowest_score= min(Student_Scores.values())
top_student=[name for name, score in Student_Scores.items() if score == highest_score]
low_student=[name for name, score in Student_Scores.items() if score == lowest_score]
print("the highest scorer in the Entire Fourtrees test out of a 100 is..... ", top_student, "who got.... ", highest_score, "marks SHES JUST TOO FOCUSED AACK HOW DID SHE END UP IN SHADOWCLAN")
print("the lowest scorer in the fourtrees test is ", low_student, "who got.... ", lowest_score, "marks becuase they NEVER pay attention and are always messing around SNOWKIT DO NOT DIG IN THE Freshkill pile AGAIN!")
print("now to find your student")
Search_WC= input("enter your student name : ").strip()
Search= Student_Scores.get(Search_WC, "not found")
print(Search)
print("SO SOORRY i had to do Firedstar AGAIN!")