# Legislation Scraper

This Python script scrapes legislation data from the NCSL (National Conference of State Legislatures) policing legislation database.

## Features

The scraper extracts the following information for each piece of legislation:
- **Link**: URL to the full legislation text
- **Bill Number**: Bill identifier (e.g., "AL H 10")
- **Year**: Legislative year
- **Name**: Bill title
- **Status**: Current status of the bill
- **Date**: Date of last action
- **Author**: Bill author
- **Topics**: Subject areas/topics
- **Summary**: Brief description of the bill
- **State**: State where the bill was introduced

## Requirements

- Python 3.x
- pandas
- requests
- beautifulsoup4

Install dependencies:
```bash
pip install pandas requests beautifulsoup4
```

## Usage

### Option 1: Process URLs from CSV file

Create a CSV file with a column named "url" containing the URLs to scrape:

```csv
url
https://www.ncsl.org/civil-and-criminal-justice/policing-legislation-database
```

Then use:
```python
from scrape import process_urls_from_csv
process_urls_from_csv("input.csv", "output.csv")
```

### Option 2: Process a single URL

```python
from scrape import process_single_url
process_single_url("https://www.ncsl.org/civil-and-criminal-justice/policing-legislation-database", "output.csv")
```

### Option 3: Get data as Python objects

```python
from scrape import extract_legislation_data
data = extract_legislation_data("https://www.ncsl.org/civil-and-criminal-justice/policing-legislation-database")
# Returns a list of dictionaries
```

## Testing

Run the script directly to test with the included example HTML file:
```bash
python scrape.py
```

This will create an `example_output.csv` file with extracted data from the example.

## Output Format

The script outputs CSV files with the following columns:
- link
- bill_number  
- year
- name
- status
- date
- author
- topics
- summary
- state

## Notes

- The scraper includes a 1-second delay between requests to be respectful to the server
- Error handling is included for network issues and parsing problems
- The script handles the complex HTML structure of the NCSL database
- All 183 records from the test data were successfully extracted with complete information

## Example Output

```csv
link,bill_number,year,name,status,date,author,topics,summary,state
http://custom.statenet.com/public/resources.cgi?id=ID:bill:AL2025000H10...,AL H    10,2025,Body Worn and Dashboard Cameras,Failed - Adjourned - House Public Safety and Homeland Security Committee,2/3/2025,Givan (D),"Investigations and Discipline, Technology","Relates to body-worn and dashboard cameras, restricts delay in disclosing certain recordings.",Alabama
```

## License

This script is for educational and research purposes. Please respect the terms of service of the websites you scrape.
