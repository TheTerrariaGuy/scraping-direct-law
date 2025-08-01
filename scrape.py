import pandas as pd
import requests
from bs4 import BeautifulSoup
import time
import re


def extract_legislation_data(url):
    """
    Extract legislation data from a given URL.
    Returns a list of dictionaries containing extracted information.
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find the target section
        section = soup.find("div", {"id": targetsectionid})
        if not section:
            print(f"Target section not found for URL: {url}")
            return []
        
        return extract_bills_from_section(section)
        
    except requests.RequestException as e:
        print(f"Error fetching URL {url}: {e}")
        return []
    except Exception as e:
        print(f"Error processing URL {url}: {e}")
        return []


def extract_bills_from_section(section):
    """
    Extract all bills from the legislation section.
    This handles the complex HTML structure with mixed tags.
    """
    bills = []
    current_state = None
    current_bill = None
    
    # Get all direct children of the section (including text nodes)
    all_children = list(section.children)
    
    i = 0
    while i < len(all_children):
        child = all_children[i]
        
        # Skip text nodes and comments
        if not hasattr(child, 'name') or not child.name:
            i += 1
            continue
        
        # Check for state header
        if child.name == 'div' and 'h2Headers1' in child.get('class', []):
            current_state = child.get_text().strip()
            i += 1
            continue
        
        # Check for bill start (div with a link)
        if child.name == 'div':
            link = child.find('a', href=True)
            if link and 'statenet.com' in link.get('href', ''):
                # Save previous bill
                if current_bill:
                    bills.append(current_bill)
                
                # Start new bill
                current_bill = {
                    'link': link.get('href'),
                    'bill_number': link.get_text().strip(),
                    'year': None,
                    'name': None,
                    'status': None,
                    'date': None,
                    'author': None,
                    'topics': None,
                    'summary': None,
                    'state': current_state
                }
                
                # Look for year within the same div as the link
                # The year appears after the link and after a <br> tag
                parent_div = link.parent
                if parent_div:
                    # Get all text content and look for year pattern
                    div_text = parent_div.get_text()
                    # Look for 4-digit year that's not part of the bill number
                    year_matches = re.findall(r'\b(\d{4})\b', div_text)
                    
                    # Filter out years that might be part of bill numbers
                    bill_number = link.get_text().strip()
                    for year_candidate in year_matches:
                        # Check if this year is not part of the bill number
                        if year_candidate not in bill_number:
                            # Additional validation: year should be reasonable (2015-2030)
                            if 2010 <= int(year_candidate) <= 2030:
                                current_bill['year'] = year_candidate
                                break
                
                i += 1
                continue
        
        # Check for bill name (div with bold style)
        if (child.name == 'div' and current_bill and 
            child.get('style') and 'font-weight: bold' in child.get('style')):
            current_bill['name'] = child.get_text().strip()
            i += 1
            continue
        
        # Check for field labels (bold tags) and extract their content
        if child.name == 'b' and current_bill:
            label = child.get_text().strip()
            
            # Get the text content from the next sibling (NavigableString)
            next_sibling = child.next_sibling
            if next_sibling and hasattr(next_sibling, 'strip'):
                content = next_sibling.strip()
                
                # Assign based on label
                if label == 'Status:':
                    current_bill['status'] = content
                elif label == 'Date of Last Action:':
                    current_bill['date'] = content
                elif label == 'Author:':
                    current_bill['author'] = content
                elif label == 'Topics:':
                    current_bill['topics'] = content
                elif label == 'Summary:':
                    current_bill['summary'] = content
        
        # HR marks end of bill
        if child.name == 'hr' and current_bill:
            bills.append(current_bill)
            current_bill = None
        
        i += 1
    
    # Don't forget the last bill
    if current_bill:
        bills.append(current_bill)
    
    return bills


def process_urls_from_csv(csv_file_path, output_file_path="output.csv"):
    """
    Process URLs from CSV file and extract legislation data.
    """
    try:
        # Load CSV file with URLs
        df = pd.read_csv(csv_file_path)
        
        # Assuming the CSV has a column named 'url' or 'URL'
        url_column = None
        for col in df.columns:
            if col.lower() in ['url', 'urls', 'link', 'links']:
                url_column = col
                break
        
        if not url_column:
            print("No URL column found in CSV. Please ensure your CSV has a column named 'url', 'URL', 'link', or 'links'")
            return
        
        all_legislation_data = []
        
        # Process each URL
        for index, row in df.iterrows():
            url = row[url_column]
            print(f"Processing URL {index + 1}/{len(df)}: {url}")
            
            legislation_data = extract_legislation_data(url)
            all_legislation_data.extend(legislation_data)
            
            # Add a small delay to be respectful to the server
            time.sleep(1)
        
        # Convert to DataFrame and save
        if all_legislation_data:
            results_df = pd.DataFrame(all_legislation_data)
            results_df.to_csv(output_file_path, index=False)
            print(f"Extracted {len(all_legislation_data)} legislation records and saved to {output_file_path}")
        else:
            print("No legislation data extracted.")
            
    except FileNotFoundError:
        print(f"CSV file not found: {csv_file_path}")
    except Exception as e:
        print(f"Error processing CSV file: {e}")


def process_single_url(url, output_file_path="single_url_output.csv"):
    """
    Process a single URL and extract legislation data.
    """
    print(f"Processing URL: {url}")
    legislation_data = extract_legislation_data(url)
    
    if legislation_data:
        results_df = pd.DataFrame(legislation_data)
        results_df.to_csv(output_file_path, index=False)
        print(f"Extracted {len(legislation_data)} legislation records and saved to {output_file_path}")
        return results_df
    else:
        print("No legislation data extracted.")
        return None



# filename = "police.html"
# filename = "statecannibis.html"
filename = "substanceuse.html"


# targetsectionid = "dnn_ctr15751_StateNetDB_linkList" # police database
# targetsectionid = "dnn_ctr15753_StateNetDB_linkList" # cannabis database
targetsectionid = "dnn_ctr16320_StateNetDB_linkList" # substance use database



# Example usage:
if __name__ == "__main__":
    # Option 1: Process URLs from CSV file
    # Uncomment the line below and replace "sample_input.csv" with your CSV file
    # process_urls_from_csv("sample_input.csv", "legislation_output.csv")
    
    # Option 2: Test with the local statecannibis.html file
    def test_with_local_file():
        """Test the scraper with the local filename file"""
        try:
            with open(filename, "r", encoding="utf-8") as f:
                html_content = f.read()
            
            soup = BeautifulSoup(html_content, 'html.parser')
            section = soup.find("div", {"id": targetsectionid})
            
            if not section:
                print(f"Target section not found in {filename}")
                return
            
            # Use the new extraction method
            legislation_data = extract_bills_from_section(section)
            
            if legislation_data:
                results_df = pd.DataFrame(legislation_data)
                results_df.to_csv(f"{filename}_output.csv", index=False)
                print(f"Extracted {len(legislation_data)} legislation records from {filename}")
                print("Sample data:")
                print(results_df.head())
                
                # Show some statistics
                print(f"\nData completeness:")
                print(f"Records with status: {results_df['status'].notna().sum()}")
                print(f"Records with date: {results_df['date'].notna().sum()}")
                print(f"Records with author: {results_df['author'].notna().sum()}")
                print(f"Records with topics: {results_df['topics'].notna().sum()}")
                print(f"Records with summary: {results_df['summary'].notna().sum()}")
                
                # Show unique states
                print(f"\nStates found: {', '.join(results_df['state'].unique())}")
                
            else:
                print(f"No legislation data extracted from {filename}")

        except Exception as e:
            print(f"Error testing with local file: {e}")
            import traceback
            traceback.print_exc()
    
    # Run the test with local file
    test_with_local_file()
    
    # Option 3: Process a live URL (uncomment to use)
    # example_url = "https://www.ncsl.org/civil-and-criminal-justice/policing-legislation-database"
    # process_single_url(example_url, "live_output.csv")
