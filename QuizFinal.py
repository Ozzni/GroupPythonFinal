#Into. to Programming: Python - Final Project code
#Avery, Leila, Josiah
#Quiz Program

#Initialize variables
Score = 0
totalQuestions = 5
Answer = ""
Q = 0
Q1 = "A young boy gets left home alone and decides to make two grown men regret their life choices using household objects.\n A: The Parent Trap B: 11 Home Alone\n C: Matilda D: Dennis the Menace"
Q2 = "A wealthy man dresses up like a bat to fight criminals because apparently calling the police isn’t enough.\n A: Spider-Man B: Iron Man \n C: Batman D: The Avengers"
Q3 = "A girl gets lost in the woods, meets seven short men, and eats food offered by a suspicious stranger. \n A: Cinderella B: Sleeping Beauty \n C: Tangled D: Snow White and the Seven Dwarfs"
Q4 = "A man spends years building an elaborate plan to get revenge on a family, but somehow a board game ends up causing more problems than expected. \n A: Jumanji B: Zathura \n C: The Game D: Night at the Museum "
Q5 = "A group of strangers gets trapped in a place where time works differently, and one man’s questionable parenting decisions turn into a very complicated family reunion. \n A: Inception B: Interstellar \n C: The Martian D: The Arrival"
QuestionList = [Q1, Q2, Q3, Q4, Q5]
QuestionAnswer = ["B", "C", "D", "A", "B"]
ValidAnswer = ["A", "B", "C", "D"]
Name = input("What is your name? ")


#Introduces the quiz
print("Movie Quiz - 5 questions")
print()

#question loop
while Q < totalQuestions:
   
    #prints the current question from list, gets answer
    print(QuestionList[Q])
    Answer = input("A, B, C, or D? ")
    
    #validating input
    while Answer not in ValidAnswer:
        Answer = input("Invalid answer. Please type A, B, C, or D ")
    
    #check if answer is correct and assign points accordingly
    if Answer == QuestionAnswer[Q]:
        print("Correct answer! ")
        Score = Score + 1
    else:
        print("Incorrect answer. ")
    
    #Iterate on the loop
    Q = Q + 1


#print final results
print("Hello,", Name, "your score is:", Score, "/", totalQuestions, "!")
