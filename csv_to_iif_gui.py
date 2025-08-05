import os
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk
import csv
from datetime import datetime

class CSVToIIFApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title("Lusayo CSV to QuickBooks IIF Converter")
        self.author = "Lusayo Nyondo"
        self.version = "1.0.0"
        self.geometry("800x600")
        self.minsize(700, 500)
        
        # Configure grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Create main container
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(1, weight=1)
        
        # Input File
        ctk.CTkLabel(self.main_frame, text="CSV File:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.csv_entry = ctk.CTkEntry(self.main_frame, width=400)
        self.csv_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        ctk.CTkButton(self.main_frame, text="Browse...", command=self.browse_csv, width=100).grid(row=0, column=2, padx=5, pady=5)
        
        # Output File
        ctk.CTkLabel(self.main_frame, text="Output IIF File:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.output_entry = ctk.CTkEntry(self.main_frame, width=400)
        self.output_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")
        ctk.CTkButton(self.main_frame, text="Browse...", command=self.browse_output, width=100).grid(row=1, column=2, padx=5, pady=5)
        
        # Options Frame
        self.options_frame = ctk.CTkFrame(self.main_frame)
        self.options_frame.grid(row=2, column=0, columnspan=3, padx=5, pady=10, sticky="ew")
        
        # Date Format
        ctk.CTkLabel(self.options_frame, text="Date Format:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.date_format = ctk.StringVar(value="%m/%d/%Y")
        ctk.CTkEntry(self.options_frame, textvariable=self.date_format, width=100).grid(row=0, column=1, padx=5, pady=5, sticky="w")
        ctk.CTkLabel(self.options_frame, text="(e.g., %m/%d/%Y for MM/DD/YYYY)").grid(row=0, column=2, padx=5, pady=5, sticky="w")
        
        # Reverse Amounts
        self.reverse_var = ctk.BooleanVar(value=False)
        ctk.CTkCheckBox(
            self.options_frame, 
            text="Reverse Amount Signs (for credit cards)",
            variable=self.reverse_var
        ).grid(row=1, column=0, columnspan=3, padx=5, pady=5, sticky="w")
        
        # Preview Area
        self.preview_label = ctk.CTkLabel(self.main_frame, text="CSV Preview:")
        self.preview_label.grid(row=3, column=0, columnspan=3, padx=5, pady=5, sticky="w")
        
        self.preview_text = ctk.CTkTextbox(self.main_frame, wrap="none")
        self.preview_text.grid(row=4, column=0, columnspan=3, padx=5, pady=5, sticky="nsew")
        
        # Status Bar
        self.status_var = ctk.StringVar(value="Ready")
        self.status_bar = ctk.CTkLabel(self.main_frame, textvariable=self.status_var, anchor="w")
        self.status_bar.grid(row=5, column=0, columnspan=3, padx=5, pady=5, sticky="ew")
        
        # Progress Bar
        self.progress = ctk.CTkProgressBar(self.main_frame)
        self.progress.grid(row=6, column=0, columnspan=3, padx=5, pady=5, sticky="ew")
        self.progress.set(0)
        
        # Convert Button
        self.convert_btn = ctk.CTkButton(
            self.main_frame, 
            text="Convert to IIF", 
            command=self.convert,
            height=40
        )
        self.convert_btn.grid(row=7, column=0, columnspan=3, padx=5, pady=10, sticky="ew")
        
        # Configure grid weights
        self.main_frame.grid_rowconfigure(4, weight=1)
        
    def browse_csv(self):
        file_path = filedialog.askopenfilename(
            title="Select CSV File",
            filetypes=(
                ("CSV files", "*.csv"),
                ("All files", "*.*")
            )
        )
        if file_path:
            self.csv_entry.delete(0, tk.END)
            self.csv_entry.insert(0, file_path)
            self.update_output_path(file_path)
            self.preview_csv(file_path)
    
    def browse_output(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".iif",
            filetypes=(
                ("IIF files", "*.iif"),
                ("All files", "*.*")
            ),
            initialfile=os.path.basename(self.output_entry.get() or "output.iif")
        )
        if file_path:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, file_path)
    
    def update_output_path(self, input_path):
        if not self.output_entry.get():
            base_name = os.path.splitext(input_path)[0]
            output_file = f"{base_name}.iif"
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, output_file)
    
    def preview_csv(self, file_path):
        try:
            with open(file_path, 'r', newline='', encoding='utf-8-sig') as f:
                preview = ''.join([next(f) for _ in range(10)])
                self.preview_text.delete(1.0, tk.END)
                self.preview_text.insert(tk.END, preview)
                self.status_var.set(f"Loaded: {os.path.basename(file_path)}")
        except Exception as e:
            self.status_var.set(f"Error: {str(e)}")
            messagebox.showerror("Error", f"Could not read file: {str(e)}")
    
    def convert(self):
        csv_path = self.csv_entry.get()
        iif_path = self.output_entry.get()
        date_format = self.date_format.get()
        reverse_amounts = self.reverse_var.get()
        
        if not csv_path or not os.path.exists(csv_path):
            messagebox.showerror("Error", "Please select a valid CSV file")
            return
            
        if not iif_path:
            messagebox.showerror("Error", "Please specify an output file")
            return
        
        try:
            self.status_var.set("Converting...")
            self.progress.set(0.2)
            self.update_idletasks()
            
            # Call the conversion function
            success = self.convert_csv_to_iif(csv_path, iif_path, date_format, reverse_amounts)
            
            self.progress.set(1.0)
            
            if success:
                self.status_var.set(f"Successfully created: {iif_path}")
                messagebox.showinfo("Success", "File converted successfully!")
            else:
                self.status_var.set("Conversion failed")
                
        except Exception as e:
            self.status_var.set("Error during conversion")
            messagebox.showerror("Error", f"Conversion failed: {str(e)}")
        finally:
            self.progress.set(0)
    
    def convert_csv_to_iif(self, csv_path, iif_path, date_format, reverse_amounts):
        try:
            with open(csv_path, 'r', newline='', encoding='utf-8-sig') as csvfile:
                # Read CSV
                reader = csv.DictReader(csvfile)
                if not reader.fieldnames:
                    raise ValueError("CSV file is empty or invalid")
                
                # Prepare IIF content
                iif_content = [
                    '!TRNS\tTRNSID\tTRNSTYPE\tDATE\tACCNT\tNAME\tAMOUNT\tDOCNUM\tMEMO',
                    '!SPL\tSPLID\tTRNSTYPE\tDATE\tACCNT\tNAME\tAMOUNT\tDOCNUM\tMEMO',
                    '!ENDTRNS',
                    ''
                ]
                
                # Process each row
                for i, row in enumerate(reader):
                    # Get fields (case-insensitive)
                    date_str = next((row[k] for k in row if k.lower() == 'date'), '')
                    amount_str = next((row[k] for k in row if k.lower() == 'amount'), '0')
                    account = next((row[k] for k in row if k.lower() in ['account', 'category']), 'Uncategorized Expense')
                    payee = next((row[k] for k in row if k.lower() in ['payee', 'name', 'vendor']), '')
                    memo = next((row[k] for k in row if k.lower() == 'memo'), '')
                    
                    # Process data
                    try:
                        date = datetime.strptime(date_str.strip(), date_format).strftime('%m/%d/%Y')
                    except (ValueError, AttributeError):
                        date = datetime.now().strftime('%m/%d/%Y')
                    
                    try:
                        amount = float(amount_str.replace('$', '').replace(',', '').strip())
                        if reverse_amounts:
                            amount = -amount
                    except (ValueError, AttributeError):
                        amount = 0.0
                    
                    # Add transaction
                    trns_id = i + 1
                    trns_type = 'GENERAL JOURNAL'
                    
                    iif_content.append(
                        f"TRNS\t{trns_id}\t{trns_type}\t{date}\t{account}\t{payee}\t{amount:.2f}\t\t{memo}"
                    )
                    
                    # Add split
                    iif_content.append(
                        f"SPL\t{trns_id}\t{trns_type}\t{date}\t\t\t{-amount:.2f}\t\t{memo}"
                    )
                    
                    iif_content.append('ENDTRNS')
                
                # Write to IIF file
                with open(iif_path, 'w', encoding='utf-8') as f:
                    f.write('\n'.join(iif_content))
                
                return True
                
        except Exception as e:
            raise Exception(f"Error converting CSV to IIF: {str(e)}")

if __name__ == "__main__":
    app = CSVToIIFApp()
    app.mainloop()
