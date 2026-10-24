import tkinter as tk

def clearInput(i):
    # clear passed entry
    inpt.delete(0, 50)
    
def addItem():
    # add new item to end
    lb.insert(tk.END, inpt.get())

def deleteItem():
    try:
        # get selected index
        index = lb.curselection()[0]
        lb.delete(index)
    except IndexError:
        pass
 
def getItem(event):
    # get selected text and display in entry
    index = lb.curselection()[0]
    seltext = lb.get(index)
    clearInput(inpt)
    inpt.insert(0, seltext)
def saveList():
    # get the list
    temp_list = list(lb.get(0, tk.END))
    # add a newline char to each line
    temp_list = [i + '\n' for i in temp_list]
    fout = open("file1.txt", "w")
    fout.writelines(temp_list)
    fout.close()    
def setList(event):
    try:
        index = lb.curselection()[0]
        # delete old text
        lb.delete(index)
    except IndexError:
        index = tk.END
    # insert edited item back into listbox at index
    lb.insert(index, inpt.get())
    clearInput(inpt)
def sortList():
    tList = list(lb.get(0, tk.END))
    tList.sort(key=str.lower)
    # delete contents of present listbox
    lb.delete(0, tk.END)
    # load listbox with sorted data
    for item in tList:
        lb.insert(tk.END, item)

try:
   # read the data file into a list
   fin = open("file1.txt", "r")
   slist = fin.readlines()
   fin.close() 
except:
# create initial data file
  str1 = """Brian A
Jonathan A
James C
Zhe C
Louis D
Jake D
Joseph H
Lewis M
Luke N
Joseph NdG
Shaun T"""
  fout = open("file1.txt", "w")
  fout.write(str1)
  fout.close()
  slist = list(str1.split("\n"))

# strip the trailing newline char
slist = [istr.rstrip() for istr in slist]
 
root = tk.Tk()
root.title("Entry Manager")
# create the listbox with a vertical scrollbar
lb = tk.Listbox(root, width=40, height=5)
lb.grid(row=0, column=0)
yscroll = tk.Scrollbar(command=lb.yview, orient=tk.VERTICAL)
yscroll.grid(row=0, column=1, sticky=tk.N+tk.S)
lb.configure(yscrollcommand=yscroll.set)
 
# use entry to display or edit selection
inpt = tk.Entry(root, width=50, bg='magenta')
inpt.insert(0, '<Enter> updates, Add adds new entry')
inpt.grid(row=1, column=0)
# pressing return or left mouse dblclick updates edited line
inpt.bind('<Return>', setList)
inpt.bind('<Double-1>', setList)
# button for sorting
sortBtn = tk.Button(root, text='Sort Record', command=sortList, width=15)
sortBtn.grid(row=2, column=0, sticky=tk.W)
# button for saving
saveBtn = tk.Button(root, text='Update Record', command=saveList, width=15)
saveBtn.grid(row=3, column=0, sticky=tk.W)
# button to add
addBtn = tk.Button(root, text='Add Record', command=addItem, width=15)
addBtn.grid(row=2, column=0, sticky=tk.E)
# button to delete
delBtn = tk.Button(root, text='Delete Item Selected', command=deleteItem, width=15)
delBtn.grid(row=3, column=0, sticky=tk.E)
# load the listbox with data
for item in slist:
    lb.insert(tk.END, item)
 
# left mouse click to display selection
lb.bind('<ButtonRelease-1>', getItem)
 
root.mainloop() #start event-response loop