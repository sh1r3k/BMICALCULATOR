import tkinter as tk

def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        bmi = weight /(height*height)
        bmi = round(bmi,2)

        if bmi < 18.5:
            result_label.config(text="BMI: "+ str(bmi)+ "(Underweight)")
        elif bmi < 25:
            result_label.config(text="BMI: "+str(bmi)+"(Normal)")
        elif bmi < 30:
            result_label.config(text="BMI: " +str(bmi)+ "(Overweight)")
        else:
            result_label.config(text="BMI: "+str(bmi)+ "(Obese)")

    except:
        result_label.config(text="Enter valid numbers")


root = tk.Tk()
root.title("BMI Calculator")
root.geometry("300x200")

tk.Label(root, text="Weight (kg)").pack()
weight_entry = tk.Entry(root)
weight_entry.pack()

tk.Label(root, text="Height (m)").pack()
height_entry = tk.Entry(root)
height_entry.pack()

tk.Button(root, text= "Calculate BMI", command=calculate_bmi).pack(pady=10)

result_label = tk.Label(root, text="")
result_label.pack()

root.mainloop()
