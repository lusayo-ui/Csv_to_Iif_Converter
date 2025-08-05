import csv
import os
from datetime import datetime

def csv_to_iif(csv_file_path, output_file=None, date_format='%m/%d/%Y', reverse_amounts=False):
    """
    Convert a CSV file to QuickBooks IIF format.
    
    Args:
        csv_file_path (str): Path to the input CSV file
        output_file (str, optional): Path to save the IIF file. If None, uses the same name as input with .iif extension
        date_format (str): Format of dates in the input CSV (default: '%m/%d/%Y')
        reverse_amounts (bool): Whether to reverse the sign of amounts (useful for credit card statements)
    
    Returns:
        str: Path to the generated IIF file
    """
    # Set default output file name if not provided
    if output_file is None:
        base_name = os.path.splitext(csv_file_path)[0]
        output_file = f"{base_name}.iif"
    
    # IIF file header
    iif_content = [
        '!TRNS	TRNSID	TRNSTYPE	DATE	ACCNT	NAME	AMOUNT	DOCNUM	MEMO',
        '!SPL	SPLID	TRNSTYPE	DATE	ACCNT	NAME	AMOUNT	DOCNUM	MEMO',
        '!ENDTRNS',
        ''
    ]
    
    # Read CSV and process transactions
    with open(csv_file_path, 'r', newline='', encoding='utf-8-sig') as csvfile:
        # Try to detect CSV dialect
        try:
            dialect = csv.Sniffer().sniff(csvfile.read(1024))
            csvfile.seek(0)
            reader = csv.DictReader(csvfile, dialect=dialect)
        except:
            # Fallback to default dialect if sniffer fails
            csvfile.seek(0)
            reader = csv.DictReader(csvfile)
        
        # Process each row in the CSV
        for row in reader:
            try:
                # Get required fields (case-insensitive)
                date_str = next((row[k] for k in row if k.lower() == 'date'), '')
                amount_str = next((row[k] for k in row if k.lower() == 'amount'), '0')
                account = next((row[k] for k in row if k.lower() in ['account', 'category']), 'Uncategorized Expense')
                payee = next((row[k] for k in row if k.lower() in ['payee', 'name', 'vendor']), '')
                memo = next((row[k] for k in row if k.lower() == 'memo'), '')
                
                # Clean and validate data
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
                
                # Create transaction entry
                trns_id = len(iif_content) + 1
                trns_type = 'GENERAL JOURNAL'  # Default transaction type
                
                # Add transaction
                iif_content.append(
                    f"TRNS\t{trns_id}\t{trns_type}\t{date}\t{account}\t{payee}\t{amount:.2f}\t\t{memo}"
                )
                
                # Add split (for double-entry accounting)
                iif_content.append(
                    f"SPL\t{trns_id}\t{trns_type}\t{date}\t\t\t{-amount:.2f}\t\t{memo}"
                )
                
                # Add end of transaction
                iif_content.append('ENDTRNS')
                
            except Exception as e:
                print(f"Error processing row {row}: {str(e)}")
    
    # Write to IIF file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(iif_content))
    
    return output_file

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Convert CSV to QuickBooks IIF format')
    parser.add_argument('input_csv', help='Path to input CSV file')
    parser.add_argument('-o', '--output', help='Output IIF file path (default: same as input with .iif extension)')
    parser.add_argument('--date-format', default='%m/%d/%Y', 
                       help='Date format in input CSV (default: %%m/%%d/%%Y)')
    parser.add_argument('--reverse-amounts', action='store_true',
                       help='Reverse the sign of amounts (useful for credit card statements)')
    
    args = parser.parse_args()
    
    try:
        output_file = csv_to_iif(
            args.input_csv,
            output_file=args.output,
            date_format=args.date_format,
            reverse_amounts=args.reverse_amounts
        )
        print(f"Successfully created IIF file: {output_file}")
    except Exception as e:
        print(f"Error: {str(e)}")
        return 1
    
    return 0

if __name__ == '__main__':
    import sys
    sys.exit(main())
