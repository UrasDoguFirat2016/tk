import tkinter as tk

root = tk.Tk()
root.title("Tk Root")
root.geometry("800x600")

class kabuk():
    def __init__(self, master):
        self.master = master
        self.button = tk.Button(master, text="Click!", command=self.on_click)
        self.button.pack()
    def on_click(self):
        self.label = tk.Label(self.master, text="I'm AI.")
        self.label.pack()
        self.button.pack_forget()

if __name__ == "__main__":
    kabuk(root)
    root.mainloop()