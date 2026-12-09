# # Creating a class named User
# class User:
#     # This is the constructor method. It runs automatically when a new object is created.
#     def __init__(self, user_id, username):
#         self.id = user_id             # Storing the user's ID
#         self.username = username      # Storing the user's username
#         self.followers = 0    # Setting default followers to 0
#         self.following =0
#     def follow(self,user):
#         user.followers+=1
#         self.following+=1
# # # Creating two user objects from the User class
# user_1 = User("001", "alice")
# user_2 = User("002", "bob")
# user_2.follow(user_1)
#
# # Printing the number of followers for user_1 (which will be 0)
# print(user_1.followers)
# print(user_1.following)
# print(user_2.followers)
# print(user_2.following)
from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
question_bank=[]
for question in question_data:
    question_text=question["text"]
    question_answer=question["answer"]
    new_question =Question(question_text,question_answer)
    question_bank.append(new_question)
quiz=QuizBrain(question_bank)
while quiz.still_has_question():
   quiz.next_question()
























