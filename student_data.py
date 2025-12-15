import csv
import numpy as np
#Q1.
with open("Exam_Score_Prediction.csv","r") as f:
    data = csv.DictReader(f)
    exam_score = []
    for i in data:
        exam_score.append(float(i["exam_score"]))
    print(exam_score)
    
#floor value
new_data = np.floor(exam_score)
print(new_data)

#round value
new_data = np.round(exam_score,1)
print(new_data)

#ceil value
new_data = np.ceil(exam_score)
print(new_data)

#minimum
new_data = np.min(exam_score)
print(new_data)

#maximum
new_data = np.max(exam_score)
print(new_data)

#mean
new_data = np.mean(exam_score)
print(new_data)

#median
new_data = np.median(exam_score)
print(new_data)

#standard  
new_data = np.std(exam_score)
print(new_data)  

#var
new_data = np.var(exam_score)
print(new_data)

#cumsum
new_data = np.cumsum(exam_score)
print(new_data)

#cumprod 
new_data = np.cumprod(exam_score)
print(new_data) 

#Q2.
with open("Exam_Score_Prediction.csv","r") as f:
    data = csv.DictReader(f)
    class_attendance = []
    for i in data:
       class_attendance.append(float(i["class_attendance"]))
    print(class_attendance)
    
new_data = np.floor(class_attendance)
print(new_data)

x = np.where(new_data<70,"not allowed","allowed")  
new_list = []
for i in x:
    if i == "not allowed":
        new_list.append(str(i))
print(new_list)  

#Q3.
with open("Exam_Score_Prediction.csv") as f:
    data = csv.DictReader(f)
    sleep_hours = []
    for i in data:
        sleep_hours.append(float(i["sleep_hours"]))
    print(sleep_hours)
    
new_list = np.array(sleep_hours, dtype = float)
print(new_list)

sleep_condition = []
for i in new_list:
    if i>6 and i<8:
        sleep_condition.append("bad")
    else:
        sleep_condition.append("good")
print(sleep_condition)
        
count = 0       
for i in new_list:
    if i>6 and i<8:
        count +=1
print(count)

#Q4.
with open("Exam_Score_Prediction.csv","r") as f:
    data = csv.DictReader(f)
    gender = []
    for i in data:
        gender.append(i["gender"])
    print(gender)
    
male = 0
female = 0
other = 0
for i in gender:
    if i == "male":
        male += 1
    elif i == "female":
        female+=1
    else:
        other += 1
print("male:",male) 
print("female:",female)
print("others:",other)       
        
        
        
        
        
        
    
    
            
     
    
        
  

        

       