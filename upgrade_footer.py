# -*- coding: utf-8 -*-
import os
import re

directory = r"c:\Users\don\Desktop\freedom\ever_grace_school_website"

new_footer = """<!-- Footer Shared Component -->
<footer class="bg-tertiary dark:bg-inverse-surface w-full pt-16 pb-8 px-margin-mobile md:px-margin-desktop text-on-tertiary dark:text-inverse-on-surface mt-auto">
    <div class="max-w-container-max mx-auto">
        <div class="grid grid-cols-1 md:grid-cols-12 gap-12 mb-12">
            
            <!-- Brand & Intro (Col span 4) -->
            <div class="md:col-span-4 flex flex-col items-start">
                <div class="flex items-center gap-3 mb-6">
                    <img src="assets/logo.png" alt="Ever Grace Logo" class="h-12 w-auto">
                    <span class="font-headline-md text-2xl font-bold text-on-tertiary leading-tight">
                        Ever Grace <br/>Public School
                    </span>
                </div>
                <p class="font-body-md text-sm opacity-80 mb-6 max-w-sm leading-relaxed">
                    Empowering minds, nurturing souls since 1995. We are committed to academic excellence and holistic student development in a modern, inclusive environment.
                </p>
                <div class="flex gap-4">
                    <a href="#" class="w-10 h-10 rounded-full bg-on-tertiary/10 flex items-center justify-center hover:bg-primary-fixed hover:text-on-primary-fixed transition-colors">
                        <span class="material-symbols-outlined text-[20px]">language</span>
                    </a>
                    <a href="#" class="w-10 h-10 rounded-full bg-on-tertiary/10 flex items-center justify-center hover:bg-primary-fixed hover:text-on-primary-fixed transition-colors">
                        <span class="material-symbols-outlined text-[20px]">share</span>
                    </a>
                    <a href="#" class="w-10 h-10 rounded-full bg-on-tertiary/10 flex items-center justify-center hover:bg-primary-fixed hover:text-on-primary-fixed transition-colors">
                        <span class="material-symbols-outlined text-[20px]">mail</span>
                    </a>
                </div>
            </div>

            <!-- Quick Links (Col span 2) -->
            <div class="md:col-span-2 md:col-start-6">
                <h4 class="font-headline-md text-lg font-semibold mb-6 border-b border-on-tertiary/20 pb-2 inline-block">Quick Links</h4>
                <ul class="flex flex-col gap-3">
                    <li><a class="font-label-md text-sm opacity-80 hover:opacity-100 hover:text-primary-fixed-dim hover:underline transition-all flex items-center gap-2" href="about.html"><span class="material-symbols-outlined text-[16px]">chevron_right</span> About Us</a></li>
                    <li><a class="font-label-md text-sm opacity-80 hover:opacity-100 hover:text-primary-fixed-dim hover:underline transition-all flex items-center gap-2" href="admissions.html"><span class="material-symbols-outlined text-[16px]">chevron_right</span> Admissions</a></li>
                    <li><a class="font-label-md text-sm opacity-80 hover:opacity-100 hover:text-primary-fixed-dim hover:underline transition-all flex items-center gap-2" href="faculty.html"><span class="material-symbols-outlined text-[16px]">chevron_right</span> Faculty</a></li>
                    <li><a class="font-label-md text-sm opacity-80 hover:opacity-100 hover:text-primary-fixed-dim hover:underline transition-all flex items-center gap-2" href="gallery.html"><span class="material-symbols-outlined text-[16px]">chevron_right</span> Gallery</a></li>
                </ul>
            </div>

            <!-- Resources (Col span 2) -->
            <div class="md:col-span-2">
                <h4 class="font-headline-md text-lg font-semibold mb-6 border-b border-on-tertiary/20 pb-2 inline-block">Resources</h4>
                <ul class="flex flex-col gap-3">
                    <li><a class="font-label-md text-sm opacity-80 hover:opacity-100 hover:text-primary-fixed-dim hover:underline transition-all flex items-center gap-2" href="notice_board.html"><span class="material-symbols-outlined text-[16px]">chevron_right</span> Notice Board</a></li>
                    <li><a class="font-label-md text-sm opacity-80 hover:opacity-100 hover:text-primary-fixed-dim hover:underline transition-all flex items-center gap-2" href="#"><span class="material-symbols-outlined text-[16px]">chevron_right</span> Alumni</a></li>
                    <li><a class="font-label-md text-sm opacity-80 hover:opacity-100 hover:text-primary-fixed-dim hover:underline transition-all flex items-center gap-2" href="#"><span class="material-symbols-outlined text-[16px]">chevron_right</span> Careers</a></li>
                    <li><a class="font-label-md text-sm opacity-80 hover:opacity-100 hover:text-primary-fixed-dim hover:underline transition-all flex items-center gap-2" href="#"><span class="material-symbols-outlined text-[16px]">chevron_right</span> Parent Portal</a></li>
                </ul>
            </div>

            <!-- Contact Us (Col span 3) -->
            <div class="md:col-span-3">
                <h4 class="font-headline-md text-lg font-semibold mb-6 border-b border-on-tertiary/20 pb-2 inline-block">Contact Us</h4>
                <ul class="flex flex-col gap-4">
                    <li class="flex items-start gap-3">
                        <span class="material-symbols-outlined mt-0.5 text-primary-fixed-dim text-[20px]">location_on</span>
                        <span class="font-body-md text-sm opacity-80">123 Education Lane,<br/>Knowledge City, ST 12345</span>
                    </li>
                    <li class="flex items-center gap-3">
                        <span class="material-symbols-outlined text-primary-fixed-dim text-[20px]">call</span>
                        <span class="font-body-md text-sm opacity-80">+1 (555) 123-4567</span>
                    </li>
                    <li class="flex items-center gap-3">
                        <span class="material-symbols-outlined text-primary-fixed-dim text-[20px]">mail</span>
                        <a href="mailto:info@evergrace.edu" class="font-body-md text-sm opacity-80 hover:text-primary-fixed-dim hover:underline transition-all">info@evergrace.edu</a>
                    </li>
                </ul>
            </div>
            
        </div>

        <!-- Bottom Bar -->
        <div class="pt-8 border-t border-on-tertiary/20 flex flex-col md:flex-row justify-between items-center gap-4">
            <p class="font-label-md text-xs opacity-70 text-center md:text-left">
                &copy; 2024 Ever Grace Public School. All rights reserved.
            </p>
            <div class="flex gap-6">
                <a class="font-label-md text-xs opacity-70 hover:opacity-100 hover:text-primary-fixed-dim transition-all" href="privacy_policy.html">Privacy Policy</a>
                <a class="font-label-md text-xs opacity-70 hover:opacity-100 hover:text-primary-fixed-dim transition-all" href="terms_and_conditions.html">Terms of Service</a>
                <a class="font-label-md text-xs opacity-70 hover:opacity-100 hover:text-primary-fixed-dim transition-all" href="#">Sitemap</a>
            </div>
        </div>
    </div>
</footer>"""

footer_pattern = re.compile(r'<!-- Footer Shared Component -->.*?</footer>', re.DOTALL)

count = 0
for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
            
        new_content = footer_pattern.sub(new_footer, content)
        
        if new_content != content:
            count += 1
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
                
print(f"Updated {count} files.")
