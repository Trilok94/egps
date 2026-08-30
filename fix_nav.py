import re

# Fix gallery.html
with open(r'c:\Users\don\Desktop\freedom\ever_grace_school_website\gallery.html', 'r', encoding='utf-8') as f:
    content = f.read()
    
# Fix the <</head> mistake
content = content.replace('<</head>', '</head>')

# Remove the old second header from gallery.html
# It starts with <a class="text-on-surface-variant... Admissions</a> and ends with </nav>
pattern = re.compile(r'<a class="text-on-surface-variant[^>]+>Admissions</a>.*?<a class="hidden md:inline-block[^>]+>Apply Now</a>\s*</nav>', re.DOTALL)
content = pattern.sub('', content)

with open(r'c:\Users\don\Desktop\freedom\ever_grace_school_website\gallery.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Fix notice_board.html
with open(r'c:\Users\don\Desktop\freedom\ever_grace_school_website\notice_board.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Notice board has two headers. Remove the second one.
# Find the second <!-- TopNavBar Shared Component --> or second <header>
# Let's just find the <!-- Mobile Nav (Simplified for demo) --> block
pattern = re.compile(r'<!-- Mobile Nav \(Simplified for demo\) -->\s*<!-- TopNavBar Shared Component -->\s*<header.*?</header>', re.DOTALL)
content = pattern.sub('', content)

# But wait, my previous Python script replaced ALL <!-- TopNavBar Shared Component --> ... </header>
# So notice_board.html has TWO identical headers inserted? Let's check exactly.
