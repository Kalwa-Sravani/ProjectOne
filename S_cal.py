import tkinter as tk
# Function to calculate sum
def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        result.set("Sum: " + str(num1 + num2))
    except:
        result.set("Invalid input")
 
# Create window
root = tk.Tk()
root.title("Simple + Calculator")
root.geometry("300x200")
 
# Input fields
tk.Label(root, text="First Number").pack()
entry1 = tk.Entry(root)
entry1.pack()
 
tk.Label(root, text="Second Number").pack()
entry2 = tk.Entry(root)
entry2.pack()
 
# Result variable
result = tk.StringVar()
 
# Button
tk.Button(root, text="Add", command=calculate).pack(pady=10)
 
# Result display
tk.Label(root, textvariable=result).pack()
 
# Run app
root.mainloop()