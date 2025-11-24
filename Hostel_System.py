# Hostel room  Allocation System

from typing import List, Dict,Optional

from datetime import datetime

class Room:

    def __init__(self, room_no: str,capacity:int,gender_type:str):
        self.roomno=room_no
        self.capacity=capacity
        self.gender_type=gender_type.upper()
        self.occupants: List[str] = []

    
    def has_vacancy(self):
       return len(self.occupants)<self.capacity



class student:
    def __init__(self,id,name,gender,year,course):
       self.student_id= id
       self.name=name
       self.gender=gender.upper()
       self.year=year
       self.course=course
       self.allocated_room: Optional[str] = None
       self.allocation_date:Optional[str] = None


class hostelsystem:
    def __init__(self):
        self.rooms:Dict[str,Room]={}
        self.students:Dict[str,student]={}



    def add_room(self,rno,cap,g):
        if cap<=0:
           print("capacity should be positive")
           return False
    

        if g.upper() not in ("M","F"):
            print("gender should be M or F")
            return False
        if rno.upper() in self.rooms:
            print("room already exist")
            return False
    
        self.rooms[rno.upper()]=Room(rno.upper(), cap, g)
        print("room added successfully")
        return True


    def add_student(self,id,name,gender,year,course):


        if year <=0:
            print("year should be positive")
            return False
    
        if id.upper() in self.students:
            print("student already exist")
            return False
    
        self.students[id.upper()]=student(id.upper(),name,gender,year,course)
        print("student is added")
        return True


    def list_rooms(self):
        if not self.rooms:
           print("no rooms found")
           return
    
        for r in self.rooms.values():
            print(f"{r.roomno}|{r.gender_type}|cap{r.capacity}|occ{len(r.occupants)}")


    def list_students(self):
        if not self.students:
           print("no students found")
           return
    
        for s in self.students.values():
            print(f"{s.student_id}|{s.name}|room:{s.allocated_room}|date:{s.allocation_date}")


    def allocate(self,id):
        id=id.upper()

        if id not in self.students:
           print("student not found")
           return False
    
        st=self.students[id]

        for r in self.rooms.values():
            if r.gender_type==st.gender and r.has_vacancy():
                r.occupants.append(id)
                st.allocated_room=r.roomno
                st.allocation_date=datetime.now().strftime("%d-%m-%y:")
                print("succesfully allocated")
                return True
        print("matching room not available")
        return False
    
    def deallocate(self,id):
        id=id.upper()

        if id not in self.students:
          print("there is no error")
          return False
        s=self.students[id]

        if s.allocated_room is None:
            print("already not allocated")
            return False
        room=self.rooms[s.allocated_room]
        room.occupants.remove(id)
        s.allocation_date=None
        s.allocation_date = None 
        print("deallocation")
        return True


    def clear_all_data(self):
        self.rooms.clear()
        self.students.clear()
        print("all data is removed successfully")





def menu():
    print("hostel menu:")
    print("1 add room:")
    print("2 view rooms:")
    print("3 add students:")
    print("4 view students:")
    print("5 allocate room:")
    print("6 deallocate room:")
    print("7 clear all data:")
    print("8 exit:")



def main():
    h=hostelsystem()

    while True:
        menu()
        ch=input("enter no between (1-8):")

        if ch=="1":
            r=input("room no:")
            c=int(input("capacity:"))
            g=input("gender(M/F):")
            h.add_room(r,c,g)


        elif ch =="2":
            h.list_rooms()

        elif ch =="3":
            id=input("id:")
            name=input("name:")
            g=input("gender:")
            y=int(input("year:"))
            c=input("course:")
            h.add_student(id, name,g,y,c)

        elif ch=="4":
            h.list_students()


        elif ch =="5":
            id=input("student id:")
            h.allocate(id)

        elif ch =="6":
            id = input("student id:")
            h.deallocate(id)

        elif ch =="7":
            break

        elif ch =="8":
            confirm = input("are you sure? (yes/no):")
            if confirm.lower()=="yes":
                h.clear_all_data()
            

        else:
            print("invalid output")




if __name__== "__main__":
    main()
    
