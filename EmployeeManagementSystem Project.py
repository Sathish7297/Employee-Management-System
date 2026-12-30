import os
from dotenv import load_dotenv
import mysql.connector

load_dotenv()
mydb=mysql.connector.connect(
   host=os.getenv("DB_HOST"),
   user=os.getenv("DB_USER"),
   password=os.getenv("DB_PASSWORD"),
   database=os.getenv("DB_NAME")
   )

#mainmenu employee management system
print("WELCOME TO EMPLOYEE MANAGEMENT SYSTEM")
print("connected sucessfully")

mycursor=mydb.cursor()
def mainmenu():
    print("1:Add Employee")
    print("2:view Employee")
    print("3:update Employee")
    print("4:delete Employee")
    print("5:view deleted Employee")
    print("6:search Employee")
    print("7:Total Employee")
    print("8:Exit")
    userclick=input("enter the choice")
    if(userclick=="1"):
        add()
    elif(userclick=="2"):
        view()
    elif(userclick=="3"):
        update()
    elif(userclick=="4"):
        delete()
    elif(userclick=="5"):
        deleteddata()
    elif(userclick=="6"):
        searching()
    elif(userclick=="7"):
        counting()
    elif(userclick=="8"):
        exit()
    else:
        print("the choices you are enterd will be wrong so once check it and try again")
        
#adding employee details
        
def add():
    register=input("Hello welcome do you want to add your details yes or no:")
    if(register=="yes"):
        while True:
            employeeid=int(input("enter the employee id:"))
            employeename=input("enter the name of the employee:")
            age=int(input("enter the age:"))
            gender=input("enter the gender:")
            department=input("enter the department:")
            salary=int(input("enter the salary:"))
            phoneno=input("enter the phone number:")
            joinningdate=input("enter the joinning date:")
            sql="insert into employeedetails values (%s,%s,%s,%s,%s,%s,%s,%s)"
            values=(employeeid,employeename,age,gender,department,salary,phoneno,joinningdate)
            mycursor.execute(sql,values)
            mydb.commit()
            print("your data you will be entered to be successfully stored in our database")
            user=input("do you add another employee details yes or no:")
            if(user=="yes"):
                continue
            else:
                print("thank you for choosing us")
                mainmenu()
                break
    else:
        print("No Employee details added")
        print("what would you like to do next?")
        print()
        print("1. View Employee Details")
        print("2. Search Employee Details")
        print("3. Back to mainmenu")
        while True:
            userget=input("choose any choices")
            if(userget=="1"):
                view()
                break
            elif(userget=="2"):
                searching()
                break
            elif(userget=="3"):
                mainmenu()
                break
            else:
                print("Invalid choice! please enter 1,2 or 3 only")
        
        
            
#viewing the added employee details
            
def view():
         mycursor.execute("select * from employeedetails")
         result=mycursor.fetchall()
         for row in result:
             for i in range(len(row)):
                 print(f"{row[i]:<12}",end="\t")
         mainmenu()
    
#change or updating the employee details
                 
def update():
    updateid=int(input("enter the employee id"))
    check="select * from employeedetails where employee_id=%s"
    mycursor.execute(check,(updateid,))
    updateresult=mycursor.fetchall()
    print(updateresult[0][0])
    for empid,name,age,gender,salary,department,phoneno,joinningdate in updateresult:
        print(empid)
        if str(empid)==str(updateid):
            userdecide=input("are you update the data yes or no :")
            if(userdecide=="yes"):
              print("1:update name")
              print("2:update age")
              print("3:update gender")
              print("4:update department")
              print("5:update salary")
              print("6:update phoneno")
              print("7:update joinning date")
              updateuser=input("enter the choices")
              if(updateuser=="1"):
                 updateemployeename=input("enter the new name:")
                 updatequery="update employeedetails set employeename=%s where employee_id=%s"
                 mycursor.execute(updatequery,(updateemployeename,updateid))
                 mydb.commit()
                 mycursor.execute("select * from employeedetails where employee_id=%s",(updateid,))
                 updateresult= mycursor.fetchone()
                 print(updateresult)
                 
                     
              elif(updateuser=="2"):
                 updateemployeeage=input("enter the age:")
                 updateagequery="update employeedetails set age=%s where employee_id=%s"
                 mycursor.execute(updateagequery,(updateemployeeage,updateid,))
                 mydb.commit()
                 mycursor.execute("select * from employeedetails where employee_id=%s",(updateid,))
                 updateresultage= mycursor.fetchone()
                 print(updateresultage)
              elif(updateuser=="3"):
                 updateemployeegender=input("enter the gender:")
                 updategenderquery="update employeedetails set gender=%s where employee_id=%s"
                 mycursor.execute(updategenderquery,(updateemployeegender,updateid))
                 mydb.commit()
                 mycursor.execute("select * from employeedetails where employee_id=%s",(updateid,))
                 updategenderresult= mycursor.fetchone()
                 print(updategenderresult)
              elif(updateuser=="4"):
                 updateemployeedepartment=input("enter the department:")
                 updatedepartmentquery="update employeedetails set department=%s where employee_id=%s"
                 mycursor.execute(updatedepartmentquery,(updateemployeedepartment,updateid))
                 mydb.commit()
                 mycursor.execute("select * from employeedetails where employee_id=%s",(updateid,))
                 updatedepartmentresult= mycursor.fetchone()
                 print(updatedepartmentresult)
              elif(updateuser=="5"):
                 updateemployeesalary=input("enter the salary:")
                 updatesalaryquery="update employeedetails set salary=%s where employee_id=%s"
                 mycursor.execute(updatesalaryquery,(updateemployeesalary,updateid))
                 mydb.commit()
                 mycursor.execute("select * from employeedetails where employee_id=%s",(updateid,))
                 updatesalaryresult= mycursor.fetchone()
                 print(updatesalaryresult)
              elif(updateuser=="6"):
                 updateemployeephoneno=input("enter the phone number:")
                 updatephonenoquery="update employeedetails set phoneno=%s where employee_id=%s"
                 mycursor.execute(updatephonenoquery,(updateemployeephoneno,updateid))
                 mydb.commit()
                 mycursor.execute("select * from employeedetails where employee_id=%s",(updateid,))
                 updatephonenoresult= mycursor.fetchone()
                 print(updatephonenoresult)
              elif(updateuser=="7"):
                 updateemployeejd=input("enter the joinning date:")
                 updatejdquery="update employeedetails set joinningdate=%s where employee_id=%s"
                 mycursor.execute(updatejdquery,(updateemployeejd,updateid))
                 mydb.commit()
                 mycursor.execute("select * from employeedetails where employee_id=%s",(updateid,))
                 updatejdresult= mycursor.fetchone()
                 print(updatejdresult)
            else:
                print("update operation cancelled..")
                print("Returning to mainmenu...")
                print("Thank You !")
                mainmenu()
                
                  
        #else:
            #print ("enter yes or no only")
            
      
        
    """else:
        print("the data you are entered will be not available check it once and try again")
        mainmenu()"""

#deleting employee details
        
def delete():
    employeid=int(input("enter the id:"))
    deletequery="select*from employeedetails where employee_id=%s"
    mycursor.execute(deletequery,(employeid,))
    deleteresult=mycursor.fetchone()
    print(deleteresult)
    if deleteresult is None:
        print("employee id you will be entered is not available check it once and try again ")
    elif(employeid==deleteresult[0]):
        deleteddatas="insert into deletedemployeedetails values (%s,%s,%s,%s,%s,%s,%s,%s)"
        mycursor.execute(deleteddatas,deleteresult)
        deleteuser=input("are you delete the data yes or no:")
        if(deleteuser=="yes"):
            deletedquery="delete from employeedetails where employee_id=%s"
            mycursor.execute(deletedquery,(employeid,))
            mydb.commit()
            print("you enter the data will be deleted")
            mainmenu()
            
#viewing deleted data
    
def deleteddata():
    deleteddata=input("are you see the deleted data yes or no:")
    if(deleteddata=="yes"):
        mycursor.execute("select * from deletedemployeedetails")
        viewdeleteddata=mycursor.fetchall()
        for row in viewdeleteddata:
            for i in range(len(row)):
                print(row[i],end="\t ")
        mainmenu()
    else:
        print("you are clicking no so the data will be not shown")
        mainmenu()
   

#searching the employee details
        
def searching():
    searchuser=input("enter employee details to serach:") 
    searchuserformat=f"%{searchuser}%" #if user entering the details will be anything. here we are using format string if user enter it will be like %sa% it will be check in to database and search it and execute it
    searchquery="select * from employeedetails where cast(employee_id as char) like %s or employeename like %s or cast(age as char) like %s or gender like %s or department like %s or cast(salary as char) like %s or phoneno like %s or joinning_date like %s"
    mycursor.execute(searchquery,(searchuserformat,searchuserformat,searchuserformat,searchuserformat,searchuserformat,searchuserformat,searchuserformat,searchuserformat))
    #print("searched")
    searchresult=mycursor.fetchall()
    for row in searchresult:
        for i in range(len(row)):
            print(row[i], end=" \t \n")
    mainmenu()
        
# total count and display all the employees

def counting():
     while True:
       usercount=input("Do you want to see total no of employee currently working here yes or no :")
       if(usercount=="yes"):
        usercount1="select count(*) from employeedetails"
        mycursor.execute(usercount1)
        resultcount=mycursor.fetchone()
        get=resultcount[0]
        print("total no of employees :"+ str(get))
        mainmenu()
        break;
       elif(usercount=="no"):
        mainmenu()
        break;
       else:
        print("enter the data correctly")
        
#exit

def exit():
    print("Thank you for choosing employee management system")
    print("Application closed sucessfully")
    
        
mainmenu()
        
    
    
        
            

