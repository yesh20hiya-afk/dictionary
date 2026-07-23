student_data = {
    "id1" : {"name":"sarah" , "class" :"V" , "subject" : "english, Math, Science"} ,
    "id2" : {"name":"David" , "class" :"V" , "subject" : "english, Math, Science"} ,
    "id3" : {"name":"sarah" , "class" :"V" , "subject" : "english, Math, Science"} ,
    "id4" : {"name":"surya" , "class" :"V" , "subject" : "english, Math, Science"} 
    
    
}
result = {}
seen_keys= []

for student_id, details in student_data.items():
    unique_key = (details["name"], details["class"], details["subject"] )
    
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details
        
for k , v in result.items():
    print(k, ":", v)
    
