# -*- coding: utf-8 -*-
import os
import re

directory = r"c:\Users\don\Desktop\freedom\ever_grace_school_website"

nav_items = [
    ("Home", "index.html"),
    ("About Us", "about.html"),
    ("Admissions", "admissions.html"),
    ("Faculty", "faculty.html"),
    ("Gallery", "gallery.html"),
    ("Notice Board", "notice_board.html")
]

footer_html = """<!-- Footer Shared Component -->
<footer class="bg-tertiary dark:bg-inverse-surface w-full py-12 px-margin-desktop grid grid-cols-1 md:grid-cols-4 gap-gutter text-on-tertiary dark:text-inverse-on-surface mt-auto">
<div class="md:col-span-1">
<span class="font-headline-md text-headline-md text-on-tertiary mb-4 block">
                Ever Grace Public School
            </span>
<p class="font-body-md text-sm opacity-80 mb-6">Empowering minds, nurturing souls since 1995.</p>
<p class="font-label-md text-xs opacity-70">&copy; 2024 Ever Grace Public School. All rights reserved.</p>
</div>
<div class="md:col-span-3 grid grid-cols-2 sm:grid-cols-4 gap-8">
<div class="flex flex-col gap-3">
<a class="font-label-md text-label-md text-tertiary-fixed-dim hover:text-on-tertiary hover:underline transition-all" href="privacy_policy.html">Privacy Policy</a>
</div>
<div class="flex flex-col gap-3">
<a class="font-label-md text-label-md text-tertiary-fixed-dim hover:text-on-tertiary hover:underline transition-all" href="terms_and_conditions.html">Terms of Service</a>
</div>
<div class="flex flex-col gap-3">
<a class="font-label-md text-label-md text-tertiary-fixed-dim hover:text-on-tertiary hover:underline transition-all" href="#">Careers</a>
</div>
<div class="flex flex-col gap-3">
<a class="font-label-md text-label-md text-tertiary-fixed-dim hover:text-on-tertiary hover:underline transition-all" href="#">Alumni</a>
</div>
</div>
</footer>"""

def get_header(active_file):
    nav_links = []
    for name, link in nav_items:
        if link == active_file:
            cls = "font-label-md text-label-md text-primary dark:text-secondary-fixed font-bold border-b-2 border-primary dark:border-secondary-fixed pb-1 hover:text-secondary dark:hover:text-secondary-fixed-dim transition-all"
        else:
            cls = "font-label-md text-label-md text-on-surface-variant dark:text-on-primary-fixed-variant hover:text-primary transition-colors hover:text-secondary dark:hover:text-secondary-fixed-dim transition-all"
        nav_links.append(f'<a class="{cls}" href="{link}">{name}</a>')
    
    nav_links_str = "\\n".join(nav_links)
    
    return f"""<!-- TopNavBar Shared Component -->
<header class="bg-surface dark:bg-primary shadow-sm docked full-width top-0 sticky z-50">
<div class="flex justify-between items-center px-margin-desktop py-4 max-w-container-max mx-auto">
<a class="text-headline-md font-headline-md font-bold text-primary dark:text-on-primary" href="index.html">
                Ever Grace Public School
            </a>
<nav class="hidden md:flex gap-gutter items-center">
{nav_links_str}
</nav>
<a class="hidden md:inline-block bg-primary text-on-primary font-label-md text-label-md px-6 py-2 rounded-lg hover:bg-secondary transition-colors shadow-sm" href="admissions.html">
                Apply Now
            </a>
<!-- Mobile Menu Toggle -->
<button class="md:hidden text-primary p-2">
<span class="material-symbols-outlined" data-icon="menu">menu</span>
</button>
</div>
</header>"""

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace Header
        header_pattern = re.compile(r'<!-- TopNavBar Shared Component -->.*?</header>', re.DOTALL)
        new_header = get_header(filename)
        if header_pattern.search(content):
            content = header_pattern.sub(new_header, content)
        else:
            alt_pattern = re.compile(r'<header.*?</header>', re.DOTALL)
            if alt_pattern.search(content):
                 content = alt_pattern.sub(new_header, content)
            else:
                 content = re.sub(r'(<body[^>]*>)', r'\\1\\n' + new_header, content, count=1)
            
        # Replace Footer
        footer_pattern = re.compile(r'<!-- Footer Shared Component -->.*?</footer>', re.DOTALL)
        if footer_pattern.search(content):
            content = footer_pattern.sub(footer_html, content)
        else:
            alt_pattern = re.compile(r'<footer.*?</footer>', re.DOTALL)
            if alt_pattern.search(content):
                 content = alt_pattern.sub(footer_html, content)
            else:
                 content = re.sub(r'(</body>)', footer_html + r'\\n\\1', content, count=1)
            
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
print("Done updating navbar and footer!")
