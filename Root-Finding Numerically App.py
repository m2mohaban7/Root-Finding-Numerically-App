import tkinter as tk
from tkinter import scrolledtext
from decimal import Decimal, getcontext
getcontext().prec = 50

# Function
class Function:
# its Attributes
    def __init__(self, degree, coefficients, xvalue=0, result=0, functionform=0, differentiationform=0, iterations=0, tolerance=1e-6):
        self.degree = degree
        self.coefficients = coefficients
        self.xvalue = xvalue
        self.result = result
        self.functionform = functionform
        self.differentiationform = differentiationform
        self.iterations = iterations
        self.tolerance = tolerance

# its Methods
    def form_the_function(self, x):
        functionform = 0
        for i in range(self.degree + 1):
            functionform += self.coefficients[i] * (x ** (self.degree - i))
        return functionform
    
    def evaluate_the_function(self, x=None):
        if x is None:
            x = Decimal(self.xvalue)
        else:
            x = Decimal(x)
        result = Decimal(0)
        for i in range(self.degree + 1):
            result += Decimal(self.coefficients[i]) * (x ** (self.degree - i))
        return float(result)

    def derivative_the_function(self, x):
        differentiationform = 0
        for i in range(self.degree):
            differentiationform += self.coefficients[i] * (self.degree - i) * (x ** (self.degree - i - 1))
        return differentiationform
    
    def get_function_string(self):
        terms = []
        for i in range(self.degree + 1):
            coeff = self.coefficients[i]
            power = self.degree - i
            if coeff == 0:
                continue
            if power == 0:
                term = f"{coeff}"
            elif power == 1:
                term = f"{coeff}*x"
            else:
                term = f"{coeff}*x^{power}"
            terms.append(term)
        if not terms:
            return "0"
        # signs
        func_str = " + ".join(terms)
        func_str = func_str.replace("+ -", "- ")
        return func_str

# Numerical Methods
def bisection_method(start, end, iterations, tolerance, degree, coefficients):
    my_func = Function(degree, coefficients)
    func1 = my_func.evaluate_the_function(start)
    func2 = my_func.evaluate_the_function(end)

    if func1 * func2 > 0:
        return "No root in this interval."
    
    for i in range(iterations):
        midpoint = (start + end) / 2
        func_mid = my_func.evaluate_the_function(midpoint)
        if func1 * func_mid < 0:
            end = midpoint
            func2 = func_mid
        else:
            start = midpoint
            func1 = func_mid
        if abs(end - start) <= tolerance:
            return f"Root is expected in [{start}, {end}] after {i+1} iterations."
    return f"Root is expected in [{start}, {end}] after max iterations."

def newton_raphson_method(initial_guess, iterations, tolerance, degree, coefficients):
    my_func = Function(degree, coefficients)
    x = initial_guess
    for i in range(iterations):
        func = my_func.evaluate_the_function(x)
        func_der = my_func.derivative_the_function(x)
        if func_der == 0:
            return "Derivative zero. Stopping."
        x_next = x - func / func_der
        if abs(x_next - x) < tolerance:
            return f"Approximated root ≈ {x_next:.10f} after {i+1} iterations"
        x = x_next
    return f"Approximated root ≈ {x:.10f} after max iterations"

# GUI
class GUI(tk.Tk):

    def __init__(self):
        super().__init__()
        self.title("Root-Finding Numerically App.")
        self.geometry("550x650")
    
        # Description
        tk.Label(self, text="Find roots of high-order equations\nUsing closed (Bisection) or open (Newton-Raphson) methods.", 
        font=("Times New Roman", 12), bg="cadetblue3").grid(row=0, column=0, columnspan=2, sticky=tk.W, padx=80, pady=10)
    
        # Degree
        tk.Label(self, text="Degree (up to 6):", font=("Times New Roman", 10)).grid(row=1, column=0, sticky=tk.W, padx=70, pady=5)
        self.degree_var = tk.IntVar(value=3)
        tk.Spinbox(self, from_=1, to=6, textvariable=self.degree_var, width=5, command=self.update_coefficients).grid(row=1, column=1, sticky=tk.W, pady=5)
    
        # Coefficients frame
        self.coeff_frame = tk.Frame(self)
        self.coeff_frame.grid(row=2, column=0, columnspan=2, pady=5)
        self.coeff_vars = []
        self.update_coefficients()
    
        # Start & End
        tk.Label(self, text="Start (a) for Bisection:", font=("Times New Roman", 10)).grid(row=3, column=0, sticky=tk.W, padx=70, pady=5)
        self.startentry = tk.Entry(self); self.startentry.grid(row=3, column=1, sticky=tk.W, pady=5)
        tk.Label(self, text="End (b) for Bisection:", font=("Times New Roman", 10)).grid(row=4, column=0, sticky=tk.W, padx=70, pady=5)
        self.endentry = tk.Entry(self); self.endentry.grid(row=4, column=1, sticky=tk.W, pady=5)
    
        # Initial Guess
        tk.Label(self, text="Initial Guess:", font=("Times New Roman", 10)).grid(row=5, column=0, sticky=tk.W, padx=70, pady=5)
        self.initialguessentry = tk.Entry(self); self.initialguessentry.grid(row=5, column=1, sticky=tk.W, pady=5)
       
        # Tolerance
        tk.Label(self, text="Tolerance:", font=("Times New Roman", 10)).grid(row=6, column=0, sticky=tk.W, padx=70, pady=5)
        self.toleranceentry = tk.Entry(self); self.toleranceentry.grid(row=6, column=1, sticky=tk.W, pady=5)
        self.toleranceentry.insert(0, "0.001")  # Default value
        # Iterations
        tk.Label(self, text="Iterations:", font=("Times New Roman", 10)).grid(row=7, column=0, sticky=tk.W, padx=70, pady=5)
        self.iterationsentry = tk.Entry(self); self.iterationsentry.grid(row=7, column=1, sticky=tk.W, pady=5)
    
        # Method
        tk.Label(self, text="Method:", font=("Times New Roman", 10)).grid(row=8, column=0, sticky=tk.W, padx=70, pady=5)
        self.methodvar = tk.StringVar(value="1")
        methods = [("Bisection", "1"), ("Newton-Raphson", "3")]
        for i, (text, val) in enumerate(methods):
            tk.Radiobutton(self, text=text, variable=self.methodvar, value=val).grid(row=8+i, column=1, sticky=tk.W, pady=2)
    
        # Run Button
        tk.Button(self, text="Let's Find The Root", command=self.run_method, background="cadetblue3").grid(row=10, column=0, columnspan=2, pady=10)
    
        # Output
        self.output_text = scrolledtext.ScrolledText(self, width=70, height=20)
        self.output_text.grid(row=11, column=0, columnspan=2)
    
    def update_coefficients(self):
        for widget in self.coeff_frame.winfo_children():
            widget.destroy()
        self.coeff_vars.clear()
        degree = self.degree_var.get()
        for i in range(degree + 1):
            tk.Label(self.coeff_frame, text=f"Coefficient for x^{degree-i}:").grid(row=i, column=0, sticky=tk.W)
            var = tk.DoubleVar()
            tk.Entry(self.coeff_frame, textvariable=var).grid(row=i, column=1, sticky=tk.W)
            self.coeff_vars.append(var)

    def run_method(self):
        # Get user input
        start = float(self.startentry.get()) if self.startentry.get() else 0
        end = float(self.endentry.get()) if self.endentry.get() else start + 1
        initial_guess = float(self.initialguessentry.get()) if self.initialguessentry.get() else start
        degree = self.degree_var.get()
        coefficients = [var.get() for var in self.coeff_vars]
        iterations = int(self.iterationsentry.get()) if self.iterationsentry.get() else 50
        tolerance = float(self.toleranceentry.get()) if self.toleranceentry.get() else 1e-6
        
        # Clear previous output
        self.output_text.delete('1.0', tk.END)
        func = Function(degree, coefficients)
        self.output_text.insert(tk.END, "Function: " + func.get_function_string() + "\n\n")

        if self.methodvar.get() == "1":  # Bisection
            output = bisection_method(start, end, iterations, tolerance, degree, coefficients)
        else:  # Newton-Raphson
            output = newton_raphson_method(initial_guess, iterations, tolerance, degree, coefficients)

        self.output_text.insert(tk.END, str(output))

GUI().mainloop()
