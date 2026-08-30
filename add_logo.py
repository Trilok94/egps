import os
import re

directory = r"c:\Users\don\Desktop\freedom\ever_grace_school_website"

navbar_pattern = re.compile(r'<a class="text-headline-md font-headline-md font-bold text-primary dark:text-on-primary" href="index\.html">\s*Ever Grace Public School\s*</a>', re.DOTALL)
navbar_replacement = r'''<a class="flex items-center gap-3 text-headline-md font-headline-md font-bold text-primary dark:text-on-primary" href="index.html">
                <img src="assets/logo.png" alt="Ever Grace Logo" class="h-10 w-auto">
                Ever Grace Public School
            </a>'''

footer_pattern = re.compile(r'<span class="font-headline-md text-headline-md text-on-tertiary mb-4 block">\s*Ever Grace Public School\s*</span>', re.DOTALL)
footer_replacement = r'''<div class="flex items-center gap-3 mb-4">
                <img src="assets/logo.png" alt="Ever Grace Logo" class="h-10 w-auto">
                <span class="font-headline-md text-headline-md text-on-tertiary">
                    Ever Grace Public School
                </span>
            </div>'''

count = 0
for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        new_content = navbar_pattern.sub(navbar_replacement, content)
        new_content = footer_pattern.sub(footer_replacement, new_content)
        
        if new_content != content:
            count += 1
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
                
print(f"Updated {count} files.")
