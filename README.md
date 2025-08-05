# Lusayo CSV to QuickBooks IIF Converter

A Python application with a modern GUI that converts transaction data from CSV format to QuickBooks IIF (Intuit Interchange Format) for easy import into QuickBooks.

**Author:** Lusayo Nyondo  
**Version:** 1.0.0

## Features

- **User-friendly GUI** with a modern, customizable interface
- **Preview** your CSV data before conversion
- **Customizable date formats** to match your CSV
- **Reverse amount signs** for credit card statements
- **Light and dark mode** support
- **Standalone executable** available for Windows

## Requirements

- Windows 7 or later (for the pre-built executable)
- Python 3.7+ (if running from source)
- QuickBooks Desktop (for importing the IIF file)

## Installation

### Option 1: Using the Pre-built Executable (Recommended for Most Users)

1. Download the latest `Lusayo_CSV_to_IIF_Converter.exe` from the [Releases](https://github.com/yourusername/csv-to-iif-converter/releases) page
2. Double-click the executable to run the application
3. No installation required - it's portable!

### Option 2: Running from Source

1. Make sure you have Python 3.7 or later installed
2. Clone or download this repository
3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```
4. Run the application:
   ```
   python csv_to_iif_gui.py
   ```

## Building the Executable

If you want to build the executable yourself:

1. Install the required build tools:
   ```
   pip install pyinstaller
   ```
2. Run the build script:
   ```
   .\build.bat
   ```
3. The executable will be created in the `dist` folder

## Usage

1. **Select your CSV file** - Click "Browse..." next to the CSV File field
2. **Choose output location** - The IIF file will be saved here
3. **Set date format** - Match the date format in your CSV (e.g., %m/%d/%Y for MM/DD/YYYY)
4. **Options**:
   - Check "Reverse Amount Signs" if you're working with credit card statements
5. **Preview** - Check the Preview tab to ensure your data looks correct
6. **Convert** - Click the "Convert to IIF" button to create the IIF file

## CSV Format

Your CSV should include these columns (case-insensitive):

- `Date`: Transaction date (formatted according to the specified format)
- `Amount`: Transaction amount (positive for income, negative for expenses)
- `Category` or `Account`: The accounting category/account
- `Payee` or `Name` or `Vendor`: The payee/vendor name
- `Memo`: Optional transaction memo/description

## Importing into QuickBooks

1. Open QuickBooks Desktop
2. Go to: File > Utilities > Import > IIF Files
3. Select the generated .iif file
4. Review the imported transactions in QuickBooks

## Troubleshooting

- **Date format issues**: Make sure the date format in the app matches your CSV file
- **Missing columns**: Ensure your CSV has at least Date and Amount columns
- **Permission errors**: Run the app as Administrator if you encounter file access issues

## License

This project is open source and available under the MIT License.
