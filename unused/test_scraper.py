import re
import html
import json

def extract_legislation_from_html_file(filename):
    """
    Test function to extract legislation data from the local HTML file
    without external dependencies
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Find the target section using simple string matching
        section_start = content.find('id="dnn_ctr15751_StateNetDB_linkList"')
        if section_start == -1:
            print("Target section not found")
            return []
        
        # Find the closing div tag (roughly)
        section_end = content.find('</div>', section_start + 1000)  # Look for next major closing div
        
        if section_end == -1:
            section_content = content[section_start:]
        else:
            section_content = content[section_start:section_end]
        
        # Extract state headers
        state_pattern = r'<div class="h2Headers1">([^<]+)<'
        states = re.findall(state_pattern, section_content)
        
        # Extract bill links
        bill_pattern = r'<a href="([^"]*statenet[^"]*)"[^>]*>([^<]+)</a>'
        bills = re.findall(bill_pattern, section_content)
        
        # Extract bill names (bold titles)
        name_pattern = r'<div style="font-weight: bold;">([^<]+)<'
        names = re.findall(name_pattern, section_content)
        
        # Extract status, dates, authors, topics, summaries
        status_pattern = r'<b>Status:</b>\s*([^<]+(?:<[^>]*>[^<]*)*?)(?:<br>|$)'
        statuses = re.findall(status_pattern, section_content)
        
        date_pattern = r'<b>Date of Last Action:</b>\s*([^<]+)'
        dates = re.findall(date_pattern, section_content)
        
        author_pattern = r'<b>Author:</b>\s*([^<]+)'
        authors = re.findall(author_pattern, section_content)
        
        topics_pattern = r'<b>Topics: </b>\s*([^<]+)'
        topics = re.findall(topics_pattern, section_content)
        
        summary_pattern = r'<b>Summary: </b>\s*([^<]+)'
        summaries = re.findall(summary_pattern, section_content)
        
        print(f"Found {len(states)} states")
        print(f"Found {len(bills)} bills")
        print(f"Found {len(names)} bill names")
        print(f"Found {len(statuses)} statuses")
        print(f"Found {len(dates)} dates")
        print(f"Found {len(authors)} authors")
        print(f"Found {len(topics)} topics")
        print(f"Found {len(summaries)} summaries")
        
        # Show first few examples
        print("\nFirst few bills:")
        for i in range(min(3, len(bills))):
            print(f"\nBill {i+1}:")
            print(f"  Link: {bills[i][0]}")
            print(f"  Number: {bills[i][1]}")
            if i < len(names):
                print(f"  Name: {names[i]}")
            if i < len(statuses):
                print(f"  Status: {statuses[i]}")
            if i < len(dates):
                print(f"  Date: {dates[i]}")
            if i < len(authors):
                print(f"  Author: {authors[i]}")
            if i < len(topics):
                print(f"  Topics: {topics[i]}")
            if i < len(summaries):
                print(f"  Summary: {summaries[i]}")
        
        return {
            'states': states,
            'bills': bills,
            'names': names,
            'statuses': statuses,
            'dates': dates,
            'authors': authors,
            'topics': topics,
            'summaries': summaries
        }
        
    except Exception as e:
        print(f"Error: {e}")
        return []

if __name__ == "__main__":
    result = extract_legislation_from_html_file("example.html")
