from bs4 import BeautifulSoup
import re

# Debug the HTML structure specifically for year extraction
def debug_year_structure():
    with open("statecannibis.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    
    soup = BeautifulSoup(html_content, 'html.parser')
    section = soup.find("div", {"id": "dnn_ctr15753_StateNetDB_linkList"})
    
    if not section:
        print("Section not found!")
        return
    
    # Find the first few bill links
    bill_links = section.find_all('a', href=lambda x: x and 'statenet.com' in x)[:3]
    
    for i, link in enumerate(bill_links):
        print(f"\n=== BILL {i+1}: {link.get_text().strip()} ===")
        print(f"Link parent: {link.parent}")
        print(f"Parent tag: {link.parent.name}")
        print(f"Parent text: {link.parent.get_text()}")
        
        # Check all siblings of the parent div
        print("\nSiblings of parent div:")
        for j, sibling in enumerate(link.parent.next_siblings):
            print(f"  [{j}] Type: {type(sibling)}")
            if hasattr(sibling, 'name'):
                print(f"      Tag: {sibling.name}")
                if sibling.name:
                    print(f"      Text: {repr(sibling.get_text().strip())}")
            else:
                print(f"      Text: {repr(str(sibling).strip())}")
            
            if j > 5:  # Limit output
                break

if __name__ == "__main__":
    debug_year_structure()
