import tkinter as tk
from tkinter import messagebox

class AdditiveCalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Additive Calculator Engine")
        self.root.geometry(("200x300"))

        # Compute buffer
        self.accumulator = 0.0

        # UI Components
        #Entry box for getting values
        self.entry = tk.Entry(root, width=30, font=("Arial", 14))
        self.entry.pack(pady=10)

        #Button which triggers the add method
        self.add_button = tk.Button(root, text="Add Number", width=20,bg="blue",fg="white", command=self.add_number)
        self.add_button.pack(pady=5)

        """self.sub_button = tk.Button(root, text="sub Number", width=20,bg="blue",fg="white", command=self.sub_number)
        self.sub_button.pack(pady=5)"""

        #button which triggers the reset function to reset all values and initialize them to default
        self.reset_button = tk.Button(root, text="Reset", width=20,bg="red",fg="white",command=self.reset_engine)
        self.reset_button.pack(pady=5)

        #Output label used to display the output
        self.output_label = tk.Label(root, text="Result: --", font=("Arial", 16))
        self.output_label.pack(pady=10)

    #method for display result
    def display_result(self,result):
        # Smart type normalization
            if result.is_integer():
                result = int(result)
  
            self.output_label.config(text=f"Result: {result}")
    #method to perform addition
    def add_number(self):
        user_input = self.entry.get()

        try:
            value = float(user_input)
            self.accumulator += value
            self.entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Invalid Input", "Provide a valid numeric payload.")
        else:
            self.display_result(self.accumulator)
    #scalable by creating methods and GUI Elements for other operations
    """def sub_number(self):
        user_input = self.entry.get()

        try:
            value = float(user_input)
            self.accumulator -= value
            self.entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Invalid Input", "Provide a valid numeric payload.")
        else:
            self.display_result(self.accumulator)"""

    #Method for values resetting
    def reset_engine(self):
        self.accumulator = 0.0
        self.output_label.config(text="Result: --")
        self.entry.delete(0, tk.END)


# Activation block
root = tk.Tk() #creating the tkinter object
app = AdditiveCalculatorGUI(root) #creating the app obj
root.mainloop() #starting the mainloop (running the GUI App)
