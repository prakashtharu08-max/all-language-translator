import re

tools = ['calculator.html', 'calendar.html', 'study-technique.html', 'pdf-file.html', 'excel.html', 'youtube-downloader.html', 'notebook.html', 'pdf-converter.html', 'currency-converter.html', 'world-clock.html', 'unit-converter.html', 'pdf-tool.html', 'weather.html', 'facebook-downloader.html']

new_urls = ""
for t in tools:
    new_urls += f'''  <url>
    <loc>https://teachingtranslator.com/{t}</loc>
    <lastmod>2024-12-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>\n'''

with open('sitemap.xml', 'r', encoding='utf-8') as f:
    sitemap = f.read()

# Insert before </urlset>
sitemap = sitemap.replace('</urlset>', new_urls + '</urlset>')

with open('sitemap.xml', 'w', encoding='utf-8') as f:
    f.write(sitemap)
    
print("Sitemap updated.")

