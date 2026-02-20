import tkinter as tk
from tkinter import ttk, messagebox
import math

class InvestmentCalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Al Meezan Multi-Fund Investment Calculator 2026")
        self.root.geometry("700x900")
        self.root.resizable(False, False)
        
        # Color scheme
        self.bg_color = "#f0f4f8"
        self.header_color = "#2c3e50"
        self.button_color = "#27ae60"
        self.root.configure(bg=self.bg_color)
        
        # Fund data
        self.fund_names = {
            "Cash Fund": "Meezan Cash Fund",
            "Income Fund": "Meezan Islamic Income Fund",
            "Equity Fund": "Meezan Islamic Fund (Equity)"
        }
        self.fund_rates = {
            "Cash Fund": 11.5,
            "Income Fund": 12.5,
            "Equity Fund": 20.0
        }
        
        self.create_widgets()
    
    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg=self.header_color, pady=20)
        header_frame.pack(fill=tk.X)
        
        header_label = tk.Label(
            header_frame,
            text="AL MEEZAN MULTI-FUND INVESTOR CALCULATOR (2026)",
            font=("Arial", 16, "bold"),
            bg=self.header_color,
            fg="white"
        )
        header_label.pack()
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_color, padx=30, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Fund Selection
        fund_label = tk.Label(
            main_frame,
            text="SELECT YOUR INVESTMENT PROGRAM:",
            font=("Arial", 11, "bold"),
            bg=self.bg_color
        )
        fund_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        self.fund_var = tk.StringVar(value="Income Fund")
        fund_dropdown = ttk.Combobox(
            main_frame,
            textvariable=self.fund_var,
            values=list(self.fund_names.keys()),
            state="readonly",
            width=40,
            font=("Arial", 10)
        )
        fund_dropdown.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        
        # Fund descriptions
        fund_info = tk.Label(
            main_frame,
            text="Cash Fund: Safest (~11.5%) | Income Fund: Balanced (~12.5%) | Equity Fund: High Growth (~20%)",
            font=("Arial", 9, "italic"),
            bg=self.bg_color,
            fg="#555"
        )
        fund_info.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(0, 15))
        
        # Current Balance
        balance_label = tk.Label(
            main_frame,
            text="Current Balance (Rs):",
            font=("Arial", 10),
            bg=self.bg_color
        )
        balance_label.grid(row=3, column=0, sticky=tk.W, pady=5)
        
        self.balance_entry = tk.Entry(main_frame, width=25, font=("Arial", 10))
        self.balance_entry.grid(row=3, column=1, sticky=tk.W, pady=5)
        self.balance_entry.insert(0, "0")
        
        # Filer Status
        filer_label = tk.Label(
            main_frame,
            text="Tax Filer Status:",
            font=("Arial", 10),
            bg=self.bg_color
        )
        filer_label.grid(row=4, column=0, sticky=tk.W, pady=5)
        
        self.filer_var = tk.StringVar(value="Yes")
        filer_dropdown = ttk.Combobox(
            main_frame,
            textvariable=self.filer_var,
            values=["Yes", "No"],
            state="readonly",
            width=22,
            font=("Arial", 10)
        )
        filer_dropdown.grid(row=4, column=1, sticky=tk.W, pady=5)
        
        # Calculation Type
        calc_label = tk.Label(
            main_frame,
            text="CALCULATION TYPE:",
            font=("Arial", 11, "bold"),
            bg=self.bg_color
        )
        calc_label.grid(row=5, column=0, sticky=tk.W, pady=(20, 5))
        
        self.calc_type_var = tk.StringVar(value="Fixed Savings")
        calc_dropdown = ttk.Combobox(
            main_frame,
            textvariable=self.calc_type_var,
            values=["Fixed Savings", "Goal Finder", "Step-Up Journey"],
            state="readonly",
            width=40,
            font=("Arial", 10)
        )
        calc_dropdown.grid(row=6, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))
        calc_dropdown.bind("<<ComboboxSelected>>", self.on_calc_type_change)
        
        # Dynamic input frame
        self.dynamic_frame = tk.Frame(main_frame, bg=self.bg_color)
        self.dynamic_frame.grid(row=7, column=0, columnspan=2, sticky=tk.W, pady=10)
        
        self.create_fixed_savings_inputs()
        
        # Calculate Button
        calc_button = tk.Button(
            main_frame,
            text="CALCULATE",
            font=("Arial", 12, "bold"),
            bg=self.button_color,
            fg="white",
            padx=40,
            pady=10,
            cursor="hand2",
            command=self.calculate
        )
        calc_button.grid(row=8, column=0, columnspan=2, pady=20)
        
        # Results Frame
        results_frame = tk.LabelFrame(
            main_frame,
            text="RESULTS",
            font=("Arial", 11, "bold"),
            bg=self.bg_color,
            padx=20,
            pady=15
        )
        results_frame.grid(row=9, column=0, columnspan=2, sticky=tk.EW, pady=10)
        
        self.results_text = tk.Text(
            results_frame,
            height=10,
            width=60,
            font=("Courier", 10),
            bg="#ecf0f1",
            relief=tk.FLAT,
            padx=10,
            pady=10
        )
        self.results_text.pack()
    
    def on_calc_type_change(self, event=None):
        # Clear dynamic frame
        for widget in self.dynamic_frame.winfo_children():
            widget.destroy()
        
        calc_type = self.calc_type_var.get()
        
        if calc_type == "Fixed Savings":
            self.create_fixed_savings_inputs()
        elif calc_type == "Goal Finder":
            self.create_goal_finder_inputs()
        elif calc_type == "Step-Up Journey":
            self.create_step_up_inputs()
    
    def create_fixed_savings_inputs(self):
        monthly_label = tk.Label(
            self.dynamic_frame,
            text="Monthly Investment (Rs):",
            font=("Arial", 10),
            bg=self.bg_color
        )
        monthly_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.monthly_entry = tk.Entry(self.dynamic_frame, width=25, font=("Arial", 10))
        self.monthly_entry.grid(row=0, column=1, sticky=tk.W, pady=5)
        self.monthly_entry.insert(0, "10000")
        
        years_label = tk.Label(
            self.dynamic_frame,
            text="Number of Years:",
            font=("Arial", 10),
            bg=self.bg_color
        )
        years_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.years_entry = tk.Entry(self.dynamic_frame, width=25, font=("Arial", 10))
        self.years_entry.grid(row=1, column=1, sticky=tk.W, pady=5)
        self.years_entry.insert(0, "5")
    
    def create_goal_finder_inputs(self):
        monthly_label = tk.Label(
            self.dynamic_frame,
            text="Monthly Investment (Rs):",
            font=("Arial", 10),
            bg=self.bg_color
        )
        monthly_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.monthly_entry = tk.Entry(self.dynamic_frame, width=25, font=("Arial", 10))
        self.monthly_entry.grid(row=0, column=1, sticky=tk.W, pady=5)
        self.monthly_entry.insert(0, "10000")
        
        target_label = tk.Label(
            self.dynamic_frame,
            text="Target Monthly Profit (Rs):",
            font=("Arial", 10),
            bg=self.bg_color
        )
        target_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        
        self.target_entry = tk.Entry(self.dynamic_frame, width=25, font=("Arial", 10))
        self.target_entry.grid(row=1, column=1, sticky=tk.W, pady=5)
        self.target_entry.insert(0, "50000")
    
    def create_step_up_inputs(self):
        years_label = tk.Label(
            self.dynamic_frame,
            text="Number of Years:",
            font=("Arial", 10),
            bg=self.bg_color
        )
        years_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        
        self.stepup_years_entry = tk.Entry(self.dynamic_frame, width=25, font=("Arial", 10))
        self.stepup_years_entry.grid(row=0, column=1, sticky=tk.W, pady=5)
        self.stepup_years_entry.insert(0, "4")
        
        info_label = tk.Label(
            self.dynamic_frame,
            text="You'll enter yearly deposits after clicking Calculate",
            font=("Arial", 9, "italic"),
            bg=self.bg_color,
            fg="#555"
        )
        info_label.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=5)
    
    def validate_number(self, value, field_name):
        try:
            num = float(value)
            if num < 0:
                messagebox.showerror("Invalid Input", f"{field_name} cannot be negative!")
                return None
            return num
        except ValueError:
            messagebox.showerror("Invalid Input", f"{field_name} must be a valid number!")
            return None
    
    def calculate(self):
        # Get common inputs
        initial_balance = self.validate_number(self.balance_entry.get(), "Current Balance")
        if initial_balance is None:
            return
        
        fund_key = self.fund_var.get()
        selected_name = self.fund_names[fund_key]
        avg_annual_return = self.fund_rates[fund_key]
        
        is_filer = self.filer_var.get() == "Yes"
        tax_rate = 0.15 if is_filer else 0.30
        net_return_rate = avg_annual_return * (1 - tax_rate)
        monthly_rate = (net_return_rate / 100) / 12
        
        calc_type = self.calc_type_var.get()
        
        if calc_type == "Fixed Savings":
            self.calculate_fixed_savings(initial_balance, monthly_rate, net_return_rate, selected_name)
        elif calc_type == "Goal Finder":
            self.calculate_goal_finder(initial_balance, monthly_rate, net_return_rate, selected_name)
        elif calc_type == "Step-Up Journey":
            self.calculate_step_up(initial_balance, monthly_rate, net_return_rate, selected_name)
    
    def calculate_fixed_savings(self, initial_balance, monthly_rate, net_return_rate, selected_name):
        monthly_deposit = self.validate_number(self.monthly_entry.get(), "Monthly Investment")
        years = self.validate_number(self.years_entry.get(), "Number of Years")
        
        if monthly_deposit is None or years is None:
            return
        
        n = years * 12
        fv = initial_balance * (1 + monthly_rate)**n + \
             monthly_deposit * (((1 + monthly_rate)**n - 1) / monthly_rate) * (1 + monthly_rate)
        
        invested = initial_balance + (monthly_deposit * n)
        self.display_results(years, invested, fv, monthly_rate, net_return_rate, selected_name)
    
    def calculate_goal_finder(self, initial_balance, monthly_rate, net_return_rate, selected_name):
        monthly_deposit = self.validate_number(self.monthly_entry.get(), "Monthly Investment")
        target_profit = self.validate_number(self.target_entry.get(), "Target Monthly Profit")
        
        if monthly_deposit is None or target_profit is None:
            return
        
        if monthly_rate == 0:
            messagebox.showerror("Error", "Monthly rate is zero. Cannot calculate.")
            return
        
        target_fv = target_profit / monthly_rate
        curr = initial_balance
        m = 0
        
        while curr < target_fv and m < 600:  # 50 year cap
            curr = (curr + monthly_deposit) * (1 + monthly_rate)
            m += 1
        
        result = f"""
{'='*60}
GOAL FINDER RESULTS - {selected_name.upper()}
{'='*60}

Target Monthly Profit:        Rs. {target_profit:,.0f}
Required Balance:             Rs. {target_fv:,.0f}
Time Needed:                  {m/12:.1f} Years ({m} months)
Monthly Investment:           Rs. {monthly_deposit:,.0f}
Total You'll Invest:          Rs. {initial_balance + (monthly_deposit * m):,.0f}
Net Return Rate (After Tax):  {net_return_rate:.2f}%

{'='*60}
        """
        
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(1.0, result)
    
    def calculate_step_up(self, initial_balance, monthly_rate, net_return_rate, selected_name):
        try:
            num_years = int(self.stepup_years_entry.get())
            if num_years <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", "Number of years must be a positive integer!")
            return
        
        # Create dialog for year-by-year inputs
        dialog = tk.Toplevel(self.root)
        dialog.title("Step-Up Investment Plan")
        dialog.geometry("400x500")
        dialog.transient(self.root)
        dialog.grab_set()
        
        tk.Label(
            dialog,
            text="Enter Monthly Deposit for Each Year",
            font=("Arial", 12, "bold")
        ).pack(pady=10)
        
        entries = []
        frame = tk.Frame(dialog)
        frame.pack(pady=10)
        
        for y in range(1, num_years + 1):
            tk.Label(frame, text=f"Year {y} Monthly Deposit (Rs):", font=("Arial", 10)).grid(
                row=y-1, column=0, sticky=tk.W, pady=5, padx=10
            )
            entry = tk.Entry(frame, width=20, font=("Arial", 10))
            entry.grid(row=y-1, column=1, pady=5, padx=10)
            entry.insert(0, str(10000 * y))  # Default progressive amounts
            entries.append(entry)
        
        def process_stepup():
            curr = initial_balance
            invested = initial_balance
            
            try:
                for y, entry in enumerate(entries, 1):
                    amt = float(entry.get())
                    if amt < 0:
                        raise ValueError(f"Year {y} amount cannot be negative")
                    for _ in range(12):
                        curr = (curr + amt) * (1 + monthly_rate)
                        invested += amt
                
                dialog.destroy()
                self.display_results(num_years, invested, curr, monthly_rate, net_return_rate, selected_name)
            except ValueError as e:
                messagebox.showerror("Invalid Input", str(e))
        
        tk.Button(
            dialog,
            text="Calculate",
            font=("Arial", 11, "bold"),
            bg=self.button_color,
            fg="white",
            padx=20,
            pady=5,
            command=process_stepup
        ).pack(pady=20)
    
    def display_results(self, years, invested, fv, monthly_rate, net_return_rate, name):
        result = f"""
{'='*60}
RESULTS FOR {name.upper()}
{'='*60}

Duration:                     {years} Years
Net Return Rate (After Tax):  {net_return_rate:.2f}%

Total You Invested:           Rs. {invested:,.0f}
Total Profit Earned:          Rs. {fv - invested:,.0f}
Final Account Value:          Rs. {fv:,.0f}
Monthly Net Profit:           Rs. {fv * monthly_rate:,.0f}

{'='*60}
        """
        
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(1.0, result)

def main():
    root = tk.Tk()
    app = InvestmentCalculatorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
