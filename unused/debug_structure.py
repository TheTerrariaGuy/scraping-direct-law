from bs4 import BeautifulSoup
import re

# Debug the HTML structure
def debug_structure():
    with open("example.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    
    soup = BeautifulSoup(html_content, 'html.parser')
    section = soup.find("div", {"id": "dnn_ctr15751_StateNetDB_linkList"})
    
    if not section:
        print("Section not found!")
        return
    
    # Look at the first few elements to understand structure
    print("=== SECTION STRUCTURE DEBUG ===")
    children = list(section.children)
    print(f"Total children: {len(children)}")
    
    # Show first 20 meaningful elements
    count = 0
    for i, child in enumerate(children):
        if hasattr(child, 'name') and child.name:
            print(f"\n[{i}] Tag: {child.name}")
            if child.get('class'):
                print(f"    Class: {child.get('class')}")
            if child.get('style'):
                print(f"    Style: {child.get('style')[:100]}")
            print(f"    Text: {child.get_text()[:100].strip()}")
            
            count += 1
            if count > 30:  # Show first 30 elements
                break
    
    print("\n=== LOOKING FOR STATUS PATTERN ===")
    # Find a few status patterns
    status_tags = section.find_all('b', string=re.compile(r'Status:'))
    for i, tag in enumerate(status_tags[:3]):
        print(f"\nStatus tag {i+1}:")
        print(f"Tag: {tag}")
        print(f"Next sibling: {tag.next_sibling}")
        print(f"Next sibling type: {type(tag.next_sibling)}")
        if hasattr(tag.next_sibling, 'strip'):
            print(f"Next sibling text: '{tag.next_sibling.strip()}'")

if __name__ == "__main__":
    debug_structure()
