import json
import os

tools_data = [
    {
        'file': 'calculator.html',
        'title': 'Free Online Calculator | Standard & Scientific Calculator',
        'desc': 'Best free online calculator. Easy to use standard and scientific calculator for math, finance, and everyday use.',
        'keywords': 'Online calculator, free calculator, scientific calculator, math calculator, basic calculator, standard calculator, digital calculator, web calculator, best calculator online, smart calculator, algebra calculator, geometry calculator, physics calculator, daily calculator, simple calculator, advanced calculator, percentage calculator, fraction calculator, homework calculator, calculator tool',
        'icon': 'fa-calculator',
        'heading': 'Calculator',
        'subheading': 'Standard & scientific calculations'
    },
    {
        'file': 'calendar.html',
        'title': 'Nepali Patro & Calendar (BS/AD) | Date Converter',
        'desc': 'View the latest Nepali calendar (Bikram Sambat BS) and Gregorian calendar (AD). Convert dates between BS and AD instantly.',
        'keywords': 'Nepali calendar, BS to AD converter, AD to BS converter, Nepali patro, Bikram Sambat, date converter, Nepali date today, Nepali calendar today, English to Nepali date, Gregorian calendar, BS calendar, Nepali festival calendar, Nepali tithi, today Nepali date, Nepali calendar app, online calendar, date calculator, Nepali panchang, Nepali events, BS to AD conversion',
        'icon': 'fa-calendar-alt',
        'heading': 'Calendar (BS & AD)',
        'subheading': 'Nepali and Gregorian dates'
    },
    {
        'file': 'study-technique.html',
        'title': 'Study Technique Tools | Pomodoro Timer & Focus Tips',
        'desc': 'Boost your productivity with our free study technique tools. Pomodoro timer, focus strategies, and smart learning tips.',
        'keywords': 'Study techniques, Pomodoro timer, study timer, focus timer, productivity tool, learning techniques, smart study, time management tool, Pomodoro technique, concentration timer, exam preparation tool, study planner, focus app, study focus, 25 minute timer, 50/10 study, active recall, spaced repetition, student tools, study hacks',
        'icon': 'fa-book-reader',
        'heading': 'Study Technique',
        'subheading': 'Pomodoro timer & focus strategies'
    },
    {
        'file': 'pdf-file.html',
        'title': 'Free PDF File Viewer & Reader Online',
        'desc': 'View and read PDF files online for free. Secure, fast, and no installation required. Best online PDF file reader.',
        'keywords': 'PDF viewer, PDF reader online, read PDF, open PDF file, view PDF online, free PDF reader, PDF file viewer, online document viewer, fast PDF reader, secure PDF viewer, PDF document reader, browser PDF viewer, PDF tool, PDF app, view PDF document, PDF reading tool, electronic document viewer, PDF software free, free PDF viewer tool, read PDF free',
        'icon': 'fa-file-pdf',
        'heading': 'PDF File Viewer',
        'subheading': 'Read PDF documents online'
    },
    {
        'file': 'excel.html',
        'title': 'Free Excel Viewer & CSV Reader Online',
        'desc': 'View and edit Excel spreadsheets and CSV files online without installing Office. Free, fast, and secure Excel viewer.',
        'keywords': 'Excel viewer online, open Excel file, CSV reader, read XLSX online, open spreadsheet, free Excel viewer, Excel file reader, online spreadsheet viewer, view CSV, XLSX viewer, XLS reader, spreadsheet tool, online Excel reader, open XLS file, Excel alternative, view Excel data, spreadsheet editor online, Excel document viewer, free CSV viewer, Excel online app',
        'icon': 'fa-file-excel',
        'heading': 'Excel Viewer',
        'subheading': 'View spreadsheets and CSV files'
    },
    {
        'file': 'youtube-downloader.html',
        'title': 'Free YouTube Video Downloader | Save Videos Fast',
        'desc': 'Download YouTube videos for free in high quality. Fast and secure YouTube video downloader without software installation.',
        'keywords': 'YouTube video downloader, download YouTube videos, free YouTube downloader, save YouTube videos, YT downloader, YouTube to MP4, download videos from YouTube, fast YouTube downloader, high quality video downloader, online video downloader, YouTube downloader HD, best YouTube downloader, YouTube video saver, YouTube offline viewer, YT video download, YouTube short downloader, online YT downloader, 1080p YouTube downloader, MP4 downloader, free video downloader',
        'icon': 'fa-youtube',
        'heading': 'YouTube Downloader',
        'subheading': 'Download videos fast and free'
    },
    {
        'file': 'notebook.html',
        'title': 'Free Online Notebook | Take Quick Notes',
        'desc': 'A fast, free online notebook to jot down your thoughts. Auto-saves locally to your browser. Private and secure notes app.',
        'keywords': 'Online notebook, free notepad, online notes, notepad online, quick notes, digital notebook, take notes online, browser notepad, text editor online, simple notebook, private notes, auto-save notepad, text pad, note taking app, online text editor, free note app, secure notebook, jot notes, sticky notes online, web notepad',
        'icon': 'fa-sticky-note',
        'heading': 'Notebook',
        'subheading': 'Jot down thoughts instantly'
    },
    {
        'file': 'pdf-converter.html',
        'title': 'Free PDF Converter | Image to PDF, Text to PDF',
        'desc': 'Convert images and text to PDF online for free. Best fast and secure online PDF converter tool.',
        'keywords': 'PDF converter, image to PDF, text to PDF, convert to PDF, JPG to PDF, PNG to PDF, free PDF converter, online PDF converter, create PDF, document to PDF, picture to PDF, best PDF converter, PDF creator tool, fast PDF converter, convert file to PDF, free document converter, make PDF, secure PDF converter, PDF maker online, export to PDF',
        'icon': 'fa-file-import',
        'heading': 'PDF Converter',
        'subheading': 'Convert images and text to PDF'
    },
    {
        'file': 'currency-converter.html',
        'title': 'Live Currency Converter & Exchange Rates',
        'desc': 'Convert currencies with live, real-time exchange rates. Free global currency converter and foreign exchange calculator.',
        'keywords': 'Currency converter, live exchange rates, foreign exchange calculator, currency exchange, USD to EUR, money converter, real-time exchange rates, global currency tool, FX rates, currency calculator, free currency converter, online exchange rates, forex calculator, world currencies, daily exchange rates, currency conversion app, money exchange online, exchange rate calculator, fiat converter, best currency converter',
        'icon': 'fa-money-bill-wave',
        'heading': 'Currency Converter',
        'subheading': 'Real-time global exchange rates'
    },
    {
        'file': 'world-clock.html',
        'title': 'World Clock & Timezone Converter',
        'desc': 'Check the current local time in cities around the world. Free world clock and timezone converter tool.',
        'keywords': 'World clock, timezone converter, global time, international clock, time difference calculator, local time, world time, timezone calculator, GMT time, UTC time, current time in, what time is it, time converter, world clock tool, check timezone, PST to EST, time across the world, online world clock, timezone map, world local time',
        'icon': 'fa-globe',
        'heading': 'World Clock',
        'subheading': 'Global timezones and time'
    },
    {
        'file': 'unit-converter.html',
        'title': 'Free Unit Converter | Length, Weight, Temperature',
        'desc': 'Fast and accurate online unit converter. Convert length, weight, temperature, volume, and more instantly.',
        'keywords': 'Unit converter, online unit converter, metric conversion, convert length, weight converter, temperature converter, distance converter, measurement converter, Celsius to Fahrenheit, kg to lbs, cm to inches, volume converter, area converter, speed converter, universal unit converter, free conversion tool, metric to imperial, conversion calculator, exact conversion, math unit converter',
        'icon': 'fa-ruler-combined',
        'heading': 'Unit Converter',
        'subheading': 'Fast and accurate unit conversions'
    },
    {
        'file': 'pdf-tool.html',
        'title': 'Free PDF Tools | Merge, Split & Edit PDF Files',
        'desc': 'Powerful free online PDF tools. Merge PDFs, split pages, and manage your PDF documents easily.',
        'keywords': 'PDF tools, merge PDF, split PDF, combine PDF, edit PDF online, free PDF tools, manage PDF, PDF editor, online PDF utility, PDF manager, extract PDF pages, PDF page remover, join PDF, cut PDF, online document tools, PDF toolbox, organize PDF, fast PDF editor, secure PDF tools, free PDF software',
        'icon': 'fa-tools',
        'heading': 'PDF Tools',
        'subheading': 'Merge, split, and manage PDFs'
    },
    {
        'file': 'weather.html',
        'title': 'Local & Global Weather Forecast',
        'desc': 'Get the latest local and global weather forecasts. Live temperature, radar, and weather conditions.',
        'keywords': 'Weather forecast, local weather, live weather, weather today, temperature today, weather map, global weather, current weather, weather radar, daily forecast, weather conditions, weather report, accurate weather, weather tool, online weather forecast, hourly weather, tomorrow weather, climate tool, meteorology online, weather app',
        'icon': 'fa-cloud-sun',
        'heading': 'Weather Forecast',
        'subheading': 'Live global weather conditions'
    },
    {
        'file': 'facebook-downloader.html',
        'title': 'Free Facebook Video Downloader',
        'desc': 'Download Facebook videos online for free. Save FB videos in high quality directly to your device.',
        'keywords': 'Facebook video downloader, download Facebook videos, save FB videos, FB downloader, free Facebook downloader, online FB video download, Facebook to MP4, fast Facebook downloader, FB video saver, download videos from Facebook, high quality FB downloader, Facebook reel downloader, FB story downloader, Facebook offline viewer, video downloader for FB, Facebook clip downloader, secure FB downloader, download Facebook reels, FB video tool, free online downloader',
        'icon': 'fa-facebook',
        'heading': 'Facebook Downloader',
        'subheading': 'Save Facebook videos offline'
    }
]

with open('contact.html', 'r', encoding='utf-8') as f:
    template_content = f.read()

for tool in tools_data:
    # We will replace title, description, keywords, og:url, og:title, og:description, canonical, and the main content.
    # The main content in contact.html is inside <div class="page-header"> and <section class="content-section">
    # We will find the boundaries and replace.
    
    html = template_content
    
    # 1. Title
    import re
    html = re.sub(r'<title>.*?</title>', f'<title>{tool["title"]}</title>', html)
    
    # 2. Description
    html = re.sub(r'<meta name=\"description\" content=\".*?\">', f'<meta name=\"description\" content=\"{tool["desc"]}\">', html)
    
    # 3. Keywords
    html = re.sub(r'<meta name=\"keywords\" content=\".*?\">', f'<meta name=\"keywords\" content=\"{tool["keywords"]}\">', html)
    
    # 4. Canonical & OG URLs
    html = re.sub(r'<link rel=\"canonical\" href=\".*?\">', f'<link rel=\"canonical\" href=\"https://teachingtranslator.com/{tool["file"]}\">', html)
    html = re.sub(r'<meta property=\"og:url\" content=\".*?\">', f'<meta property=\"og:url\" content=\"https://teachingtranslator.com/{tool["file"]}\">', html)
    
    # 5. OG Title & Desc
    html = re.sub(r'<meta property=\"og:title\" content=\".*?\">', f'<meta property=\"og:title\" content=\"{tool["title"]}\">', html)
    html = re.sub(r'<meta property=\"og:description\" content=\".*?\">', f'<meta property=\"og:description\" content=\"{tool["desc"]}\">', html)
    html = re.sub(r'<meta name=\"twitter:title\" content=\".*?\">', f'<meta name=\"twitter:title\" content=\"{tool["title"]}\">', html)
    html = re.sub(r'<meta name=\"twitter:description\" content=\".*?\">', f'<meta name=\"twitter:description\" content=\"{tool["desc"]}\">', html)

    # 6. Main Content Block replacement
    # We will replace everything between <!-- ===== HEADER ===== --> (or similar) and <!-- ===== FOOTER ===== -->
    header_start = html.find('<header class=\"page-header\">')
    if header_start == -1:
        header_start = html.find('<div class=\"page-header\">')
    
    footer_start = html.find('<!-- ===== FOOTER ===== -->')
    
    if header_start != -1 and footer_start != -1:
        new_content = f'''<div class=\"page-header\">
        <div class=\"page-icon\"><i class=\"fas {tool['icon']}\"></i></div>
        <h1>{tool['heading']}</h1>
        <p>{tool['subheading']}</p>
    </div>

    <section class=\"content-section\">
        <div class=\"translator-card\" style=\"padding: 40px; text-align: center;\">
            <!-- Mock UI for the Tool -->
            <div style=\"padding: 60px 20px; background: rgba(255,255,255,0.02); border: 1px dashed var(--glass-border-hover); border-radius: var(--radius-md);\">
                <i class=\"fas {tool['icon']}\" style=\"font-size: 48px; color: var(--primary-light); margin-bottom: 20px;\"></i>
                <h2 style=\"font-size: 24px; margin-bottom: 15px;\">{tool['heading']} UI Workspace</h2>
                <p style=\"color: var(--text-2); margin-bottom: 25px;\">The interface for {tool['heading']} goes here. Enter details or upload files to begin.</p>
                <button class=\"translate-btn\" style=\"max-width: 250px; margin: 0 auto;\">
                    <i class=\"fas fa-play\"></i>
                    <span>Start {tool['heading']}</span>
                    <div class=\"btn-shine\"></div>
                </button>
            </div>
        </div>
    </section>
    
    '''
        html = html[:header_start] + new_content + html[footer_start:]
    
    # Navbar Active State update (optional, but good to clean up)
    # Remove 'active' class from Contact if it exists
    html = html.replace('<li><a href=\"contact.html\" class=\"active\">Contact</a></li>', '<li><a href=\"contact.html\">Contact</a></li>')

    # Add Tools link to Navbar if it doesn't exist in contact.html (it might not yet)
    if '<li><a href=\"index.html#tools\">Tools</a></li>' not in html:
        html = html.replace('<li><a href=\"index.html\">Home</a></li>', '<li><a href=\"index.html\">Home</a></li>\\n                <li><a href=\"index.html#tools\">Tools</a></li>')
    
    with open(tool['file'], 'w', encoding='utf-8') as out_f:
        out_f.write(html)
        print(f"Generated {tool['file']}")

