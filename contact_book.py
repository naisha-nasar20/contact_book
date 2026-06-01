from tkinter import *
import pymysql
from tkinter import messagebox
root=Tk()
root.title("Contact Book")
root.config(bg="turquoise")
root.geometry("1500x1500")
l1=Label(root,text="CONTACT BOOK",font=("outfit",50,"bold"),bg="turquoise",fg="black",
         anchor="center")
l1.pack()

db=pymysql.connect(user="root",password="root",host="localhost")
cursor=db.cursor()
cursor.execute("CREATE DATABASE IF NOT EXISTS contact_book")
cursor.execute("USE contact_book")
cursor.execute("""CREATE TABLE IF NOT EXISTS contact_info(firstname VARCHAR(50),lastname VARCHAR(50),email VARCHAR(50),contact_no VARCHAR(50),address VARCHAR(50))""")

def add_contact():
    root1=Tk()
    root1.title("Add contact")
    root1.config(bg="turquoise")
    root1.geometry("1000x1000")
    l1=Label(root1,text="ADD A NEW CONTACT DETAILS",font=("helvetica",35,'bold'),bg="turquoise",fg='black')
    l1.pack()
    l2=Label(root1,text="Enter the details of the contact to be added:",font=("arial",25,'bold'),bg="turquoise",fg='black')
    l2.place(x=100,y=100)
    l3=Label(root1,text="First name : ",font=("outfit",23,'bold'),bg="turquoise",fg='black')
    l3.place(x=150,y=200)
    first_name=StringVar()
    e1=Entry(root1,bd=8,bg="white",fg="black",width=50)
    e1.place(x=350,y=210)
    l4=Label(root1,text="Last name : ",font=("outfit",23,'bold'),bg="turquoise",fg='black')
    l4.place(x=150,y=250)
    last_name=StringVar()
    e2=Entry(root1,bd=8,bg="white",fg="black",width=50)
    e2.place(x=350,y=260)
    l5=Label(root1,text="Email : ",font=("outfit",23,'bold'),bg="turquoise",fg='black')
    l5.place(x=150,y=300)
    Email=StringVar()
    e3=Entry(root1,bd=8,bg="white",fg="black",width=50)
    e3.place(x=350,y=310)
    l6=Label(root1,text="Contact No: ",font=("outfit",23,'bold'),bg="turquoise",fg='black')
    l6.place(x=150,y=350)
    contact_no=StringVar()
    e4=Entry(root1,bd=8,bg="white",fg="black",width=50)
    e4.place(x=350,y=360)
    l7=Label(root1,text="Address : ",font=("outfit",23,'bold'),bg="turquoise",fg='black')
    l7.place(x=150,y=400)
    adrs=StringVar()
    e5=Entry(root1,bd=8,bg="white",fg="black",width=50)
    e5.place(x=350,y=410)
    def add_function(e1,e2,e3,e4,e5):
        firstname=e1.get()
        lastname=e2.get()
        email=e3.get()
        contactno=e4.get()
        address=e5.get()
        if firstname and lastname and email and contactno and address:
            messagebox.showinfo("Completed","New contact has successfully added. Thankyou!")
            db=pymysql.connect(user="root",password="root",host="localhost",db="contact_book")
            cursor=db.cursor()
            values=[(firstname,lastname,email,contactno,address)]
            sql="insert into contact_info values(%s,%s,%s,%s,%s)"
            cursor.executemany(sql,values)
            db.commit()
            db.close()
        else:
            messagebox.showwarning("warning","All fields are mandatory")
            
    b1=Button(root1,text="ADD",font=("arial",20,'bold'),bd=5,command=lambda:add_function(e1,e2,e3,e4,e5))
    b1.place(x=150,y=500)
    b2=Button(root1,text="QUIT",font=("arial",20,'bold'),bd=5,command=lambda:root1.destroy())
    b2.place(x=350,y=500)
    root1.mainloop()
def view_contact():
    root2=Tk()
    root2.title("show contact list")
    root2.geometry("1500x1500")
    root2.config(bg="turquoise")
    l1=Label(root2,text="CONTACT LIST",font=("outfit",25,'bold'),fg='black',bg='turquoise')
    l1.pack()
    db=pymysql.connect(user="root",password="root",host="localhost",db="contact_book")
    cursor=db.cursor()
    cursor.execute("SELECT firstname,lastname,email,contact_no,address from contact_info")
    records=cursor.fetchall()
    if not records:
        no_data=Label(root2,text="no conatcts found in databsae")
        no_data.pack()
    else:
        grid_frame = Frame(root2, bg="turquoise")
        grid_frame.pack(pady=10, padx=20, anchor="w")
        headers = ["Firstname", "Lastname", "Email", "ContactNo", "Address"]
        for col_idx, text in enumerate(headers):
            Label(grid_frame, text=text,font=("outfit", 20, 'bold'),fg='black',bg='turquoise',width=15,anchor="w").grid(row=0, column=col_idx, padx=5, pady=5)
        for row_idx, row in enumerate(records, start=1):
            for col_idx, data in enumerate(row):
                Label(grid_frame,text=str(data),font=("outfit", 20),fg='black',bg='turquoise',width=15,anchor="w").grid(row=row_idx, column=col_idx, padx=5, pady=2)
    db.commit()
    db.close()
    b1=Button(root2,text="CLOSE",font=("arial",20,'bold'),bd=5,command=lambda:root2.destroy())
    b1.pack(pady=10)
    root2.mainloop()
def search_contact():
    root3 = Tk()
    root3.title("search contact")
    root3.geometry("1000x1000")
    root3.config(bg="turquoise")
    l1 = Label(root3, text="SEARCH FOR A CONTACT", font=("outfit", 25, 'bold'), fg='black', bg='turquoise')
    l1.pack(pady=10)
    l2 = Label(root3, text="Enter Name to Search:", font=("outfit", 16), bg="turquoise", fg="black")
    l2.pack(pady=5)
    
    e1 = Entry(root3, font=("outfit", 16), width=30)
    e1.pack(pady=5)
    f1 = Frame(root3, bg="turquoise")
    f1.pack(pady=20)
    def execute_search():
        for widget in f1.winfo_children():
            widget.destroy()
            
        search_query = e1.get().strip()
        
        if not search_query:
            messagebox.showwarning("Input Error", "Please enter a name to search.")
            return
            
        try:
            db = pymysql.connect(host="localhost",user="root",password="root",database="contact_book")
            cursor = db.cursor()
            query = "SELECT firstname, lastname, email, contact_no, address FROM contact_info WHERE TRIM(firstname) LIKE %s OR TRIM(lastname) LIKE %s OR CONCAT(TRIM(firstname),' ',TRIM(lastname))LIKE %s"
            cursor.execute(query, (f"%{search_query}%", f"%{search_query}%",f"%{search_query}%"))
            records = cursor.fetchall()
            
            if records:
                header_text = f"{'Firstname':<20}{'Lastname':<20}{'Email':<25}{'ContactNo':<20}{'Address':<20}"
                header = Label(f1, text=header_text, font=("outfit", 16, 'bold'), fg='black', bg='turquoise')
                header.pack(anchor="w")
                for row in records:
                    display_text = f"{row[0]:<20}{row[1]:<20}{row[2]:<25}{row[3]:<20}{row[4]:<20}"
                    contact = Label(f1, text=display_text, font=("outfit", 14), fg='black', bg='turquoise')
                    contact.pack(anchor="w")
            else:
                no_data = Label(f1, text="No contacts found matching that name.", font=("outfit", 14, "italic"), fg="red", bg="turquoise")
                no_data.pack()
                
            cursor.close()
            db.close()
            
        except Exception as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    b1 = Button(root3, text="SEARCH", font=("arial", 16, 'bold'), bd=5, command=execute_search, bg="black", fg="white")
    b1.pack(pady=10)
    b2 = Button(root3, text="CLOSE", font=("arial", 20, 'bold'), bd=5, command=root3.destroy)
    b2.pack(pady=10)
    root3.mainloop()
def update_contact():
    root4 = Tk()
    root4.title("update contact")
    root4.geometry("1000x1000")
    root4.config(bg="turquoise")
    l1 = Label(root4, text="UPDATE A CONTACT", font=("outfit", 25, 'bold'), fg='black', bg='turquoise')
    l1.pack(pady=10)
    Label(root4, text="Enter Firstname of contact to update:", font=("outfit", 14), bg="turquoise").pack(pady=5)
    name_entry = Entry(root4, font=("outfit", 14), width=30)
    name_entry.pack(pady=5)
    Label(root4, text="Enter New Contact Number:", font=("outfit", 14), bg="turquoise").pack(pady=5)
    phone_entry = Entry(root4, font=("outfit", 14), width=30)
    phone_entry.pack(pady=5)
    Label(root4, text="Enter New Email Address:", font=("outfit", 14), bg="turquoise").pack(pady=5)
    email_entry = Entry(root4, font=("outfit", 14), width=30)
    email_entry.pack(pady=5)
    def execute_update():
        target_name = name_entry.get().strip()
        new_phone = phone_entry.get().strip()
        new_email = email_entry.get().strip()
        if not target_name or not new_phone or not new_email:
            messagebox.showwarning("Warning", "All fields are mandatory!")
            return
            
        try:
            db = pymysql.connect(user="root",password="root",host="localhost",database="contact_book" )
            cursor = db.cursor()
            sql = """UPDATE contact_info SET contact_no = %s, email = %s WHERE TRIM(firstname) = %s"""
            cursor.execute(sql, (new_phone, new_email, target_name))
            db.commit() 
            
            if cursor.rowcount > 0:
                messagebox.showinfo("Success", f"Contact details for '{target_name}' updated successfully!")
                name_entry.delete(0, END)
                phone_entry.delete(0, END)
                email_entry.delete(0, END)
            else:
                messagebox.showwarning("Not Found", f"No contact found with the firstname '{target_name}'.")
                
            cursor.close()
            db.close()
            
        except Exception as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    b1 = Button(root4, text="UPDATE", font=("arial", 16, 'bold'), bd=5, command=execute_update, bg="black", fg="white")
    b1.pack(pady=20)
    b2 = Button(root4, text="CLOSE", font=("arial", 20, 'bold'), bd=5, command=root4.destroy)
    b2.pack(pady=10)
    root4.mainloop()
def delete_contact():
    root5 = Tk()
    root5.title("delete contact")
    root5.geometry("1000x1000")
    root5.config(bg="turquoise")
    l1 = Label(root5, text="DELETE A CONTACT", font=("outfit", 25, 'bold'), fg='black', bg='turquoise')
    l1.pack(pady=10)
    l2=Label(root5, text="Enter Firstname of contact to delete:", font=("outfit", 14), bg="turquoise")
    l2.pack(pady=10)
    e1 = Entry(root5, font=("outfit", 14), width=30)
    e1.pack(pady=5)
    
    def execute_delete():
        target_name = e1.get().strip()
        
        if not target_name:
            messagebox.showwarning("Warning", "Please enter a name to delete.")
            return
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to permanently delete '{target_name}'?")
        if not confirm:
            return
            
        try:
            db = pymysql.connect(user="root",password="root",host="localhost",database="contact_book")
            cursor = db.cursor()
            sql = "DELETE FROM contact_info WHERE TRIM(firstname) = %s"
            cursor.execute(sql, (target_name,))
            db.commit()  
            
            if cursor.rowcount > 0:
                messagebox.showinfo("Success", f"Contact '{target_name}' deleted successfully!")
                e1.delete(0, END)
            else:
                messagebox.showwarning("Not Found", f"No contact found with the firstname '{target_name}'.")
                
            cursor.close()
            db.close()
            
        except Exception as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    b1 = Button(root5, text="DELETE", font=("arial", 16, 'bold'), bd=5, command=execute_delete, bg="red", fg="white")
    b1.pack(pady=20)
    
    b2 = Button(root5, text="CLOSE", font=("arial", 20, 'bold'), bd=5, command=root5.destroy)
    b2.pack(pady=10)
    
    root5.mainloop()
    
    
b1=Button(root,text="     ADD CONTACT      ",font=("outfit",30,'bold'),fg='light blue',bg='black',cursor='hand1',bd=8,relief='raised',command=add_contact)
b1.pack(pady=15)
b2=Button(root,text='VIEW CONTACT LIST ',font=("outfit",30,'bold'),fg='light blue',bg='black',cursor='hand1',bd=8,relief='raised',command=view_contact)
b2.pack(pady=15)
b3=Button(root,text=" SEARCH CONTACT   ",font=("outfit",30,'bold'),bd=8,relief='raised',fg='light blue',bg='black',cursor='hand1',command=search_contact)
b3.pack(pady=15)
b4=Button(root,text="   UPDATE CONTACT  ",font=("outfit",30,'bold'),fg='light blue',bg='black',cursor='hand1',bd=8,relief='raised',command=update_contact)
b4.pack(pady=15)
b5=Button(root,text="   DELETE CONTACT  ",font=("outfit",30,'bold'),fg='light blue',bg='black',cursor='hand1',bd=8,relief='raised',command=delete_contact)
b5.pack(pady=15)
b6=Button(root,text="            CLOSE             ",command=root.destroy,font=("outfit",30,'bold'),fg='light blue',bg='black',cursor='hand1',bd=8,relief='raised')
b6.pack(pady=15)
root.mainloop()
