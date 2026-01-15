#nested decisions in python

print("***welcome to weekend planner***")


name=input("enter your name:")
mood=input("enter your mood (happy/sad/tired:").lower()
budget=int(input("enter your budget ($):"))
weather=input("weather today? (sunny/rainy/cold):").lower()
company=input("who are you with? (alone/friend/family):").lower()

print("\n planner weekend..\n")

if mood == "happy":
    if budget > 1000:
       if weather == "sunny":
          if company == "friends":
              print(f"Dear {name}, for an outdoor movie + street food party!")
          else:
              print("watch block buster movie!")
       else:
           print("order pizza + netflix at home!")
    else: 
        print("watch comedy movie on mobile with snacks!!!")
        
elif mood =="sad":
    if company == "alone":
        print("watch motivational movie and order comfort food!")
    else:
        if budget > 500:
            print("ice-cream + feel-good movie with loved once!")
        else:
            print("team + old classic movie!")
            
elif mood == "tired":
    if weather == "cold":
        print("sleep early + light music! ")
      
    else:
        if bugdet > 300:
            print("fast food + and watch comedy show !")
        else:
             print("relax with music or book!")
else:
    print("mood not recognized. just relax and enjoy ")