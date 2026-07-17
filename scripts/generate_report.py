import os
import json
from datetime import datetime

TOOLS_DIR = os.path.join(os.path.dirname(__file__), '..', 'tools')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'docs', 'data')

def parse_tools():
    """Read all markdown files in tools/ and extract metadata."""
    tools_data = []
    files = sorted([f for f in os.listdir(TOOLS_DIR) if f.endswith('.md')])
    
    for filename in files:
        filepath = os.path.join(TOOLS_DIR, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.strip().split('\n')
        title = lines[0].replace('#', '').strip() if lines else filename
        subtitle = ''
        for line in lines[1:]:
            if line.startswith('## The Shift'):
                subtitle = line.replace('## The Shift:', '').strip()
                break
        
        # Extract tool names from H2 headings (excluding "The Shift" and "Verdict Table")
        tools = []
        for line in lines:
            if line.startswith('## ') and 'Shift' not in line and 'Verdict' not in line:
                tools.append(line.replace('##', '').strip())
        
        tools_data.append({
            'filename': filename,
            'title': title,
            'subtitle': subtitle,
            'tools': tools,
            'content': content
        })
    
    return tools_data

def generate_report():
    """Generate the JSON data file for the web dashboard."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    tools_data = parse_tools()
    
    report = {
        'generated': datetime.now().isoformat(),
        'year': 2026,
        'total_categories': len(tools_data),
        'total_tools': sum(len(t['tools']) for t in tools_data),
        'categories': tools_data
    }
    
    output_path = os.path.join(OUTPUT_DIR, 'report.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=4, ensure_ascii=False)
    
    print(f"Report generated: {len(tools_data)} categories, {report['total_tools']} tools analyzed.")
    print(f"Output: {output_path}")
    
    return report

if __name__ == '__main__':
    generate_report()
