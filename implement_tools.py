# -*- coding: utf-8 -*-
import re

tools_logic = {
    'calculator.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 30px; max-width: 400px; margin: 0 auto;">
        <input type="text" id="calcDisplay" readonly style="width: 100%; padding: 15px; font-size: 24px; text-align: right; background: rgba(0,0,0,0.2); border: 1px solid var(--glass-border); border-radius: 8px; color: #fff; margin-bottom: 20px;">
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px;">
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="clearCalc()">C</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('(')">(</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc(')')">)</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px; color:var(--primary-light)" onclick="appendToCalc('/')">/</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('7')">7</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('8')">8</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('9')">9</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px; color:var(--primary-light)" onclick="appendToCalc('*')">X</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('4')">4</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('5')">5</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('6')">6</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px; color:var(--primary-light)" onclick="appendToCalc('-')">-</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('1')">1</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('2')">2</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('3')">3</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px; color:var(--primary-light)" onclick="appendToCalc('+')">+</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('0')">0</button>
            <button class="action-btn" style="width:100%; height:50px; font-size:18px;" onclick="appendToCalc('.')">.</button>
            <button class="translate-btn" style="grid-column: span 2; padding:0;" onclick="calculate()">=</button>
        </div>
    </div>
</section>
<script>
    const display = document.getElementById('calcDisplay');
    function appendToCalc(val) { display.value += val; }
    function clearCalc() { display.value = ''; }
    function calculate() {
        try { display.value = eval(display.value); }
        catch (e) { display.value = 'Error'; setTimeout(clearCalc, 1000); }
    }
</script>
''',
    'study-technique.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 40px; text-align: center; max-width: 500px; margin: 0 auto;">
        <h2 style="font-size: 24px; margin-bottom: 20px;">Pomodoro Timer</h2>
        <div id="timerDisplay" style="font-size: 72px; font-weight: 800; color: var(--primary-light); margin-bottom: 30px; font-family: monospace;">25:00</div>
        <div style="display: flex; justify-content: center; gap: 15px;">
            <button id="startBtn" class="translate-btn" style="width: auto; padding: 10px 25px;">Start</button>
            <button id="pauseBtn" class="translate-btn" style="width: auto; padding: 10px 25px; background: #475569;">Pause</button>
            <button id="resetBtn" class="translate-btn" style="width: auto; padding: 10px 25px; background: #ef4444;">Reset</button>
        </div>
    </div>
</section>
<script>
    let timeLeft = 25 * 60;
    let timerId = null;
    const display = document.getElementById('timerDisplay');
    
    function updateDisplay() {
        const m = Math.floor(timeLeft / 60).toString().padStart(2, '0');
        const s = (timeLeft % 60).toString().padStart(2, '0');
        display.textContent = ${m}:;
    }
    
    document.getElementById('startBtn').addEventListener('click', () => {
        if (timerId) return;
        timerId = setInterval(() => {
            if (timeLeft > 0) { timeLeft--; updateDisplay(); }
            else { clearInterval(timerId); alert("Pomodoro Complete! Take a break."); timerId = null; }
        }, 1000);
    });
    
    document.getElementById('pauseBtn').addEventListener('click', () => {
        clearInterval(timerId); timerId = null;
    });
    
    document.getElementById('resetBtn').addEventListener('click', () => {
        clearInterval(timerId); timerId = null; timeLeft = 25 * 60; updateDisplay();
    });
</script>
''',
    'notebook.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 20px;">
        <div class="panel-header" style="margin-bottom: 10px;">
            <span class="panel-label">Auto-saving Notebook</span>
            <div class="panel-actions"><button class="action-btn" id="clearNoteBtn" title="Clear Notes"><i class="fas fa-trash"></i></button></div>
        </div>
        <textarea id="notebookArea" placeholder="Start typing your notes here... They will be saved automatically to your browser." style="width: 100%; min-height: 400px; background: transparent; border: none; outline: none; color: var(--text-1); font-family: var(--font); font-size: 15px; resize: vertical; padding: 10px;"></textarea>
    </div>
</section>
<script>
    const noteArea = document.getElementById('notebookArea');
    noteArea.value = localStorage.getItem('my_notebook') || '';
    noteArea.addEventListener('input', () => {
        localStorage.setItem('my_notebook', noteArea.value);
    });
    document.getElementById('clearNoteBtn').addEventListener('click', () => {
        if(confirm("Are you sure you want to clear your notes?")) {
            noteArea.value = '';
            localStorage.removeItem('my_notebook');
        }
    });
</script>
''',
    'unit-converter.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 30px; max-width: 500px; margin: 0 auto;">
        <h2 style="font-size: 20px; margin-bottom: 20px; text-align: center;">Length Converter</h2>
        <div style="display: flex; gap: 10px; align-items: center; margin-bottom: 20px;">
            <input type="number" id="unitInput" value="1" style="flex: 1; padding: 10px; background: rgba(0,0,0,0.2); border: 1px solid var(--glass-border); color: #fff; border-radius: 5px;">
            <select id="unitFrom" style="flex: 1; padding: 10px; background: var(--bg-2); border: 1px solid var(--glass-border); color: #fff; border-radius: 5px;">
                <option value="1">Meters</option>
                <option value="1000">Kilometers</option>
                <option value="0.01">Centimeters</option>
                <option value="1609.34">Miles</option>
                <option value="0.3048">Feet</option>
                <option value="0.0254">Inches</option>
            </select>
        </div>
        <div style="text-align: center; margin-bottom: 20px;"><i class="fas fa-equals" style="color: var(--text-3);"></i></div>
        <div style="display: flex; gap: 10px; align-items: center;">
            <input type="text" id="unitOutput" readonly style="flex: 1; padding: 10px; background: rgba(0,0,0,0.2); border: 1px solid var(--glass-border); color: #fff; border-radius: 5px;">
            <select id="unitTo" style="flex: 1; padding: 10px; background: var(--bg-2); border: 1px solid var(--glass-border); color: #fff; border-radius: 5px;">
                <option value="1">Meters</option>
                <option value="1000">Kilometers</option>
                <option value="0.01">Centimeters</option>
                <option value="1609.34">Miles</option>
                <option value="0.3048" selected>Feet</option>
                <option value="0.0254">Inches</option>
            </select>
        </div>
    </div>
</section>
<script>
    const uIn = document.getElementById('unitInput');
    const uOut = document.getElementById('unitOutput');
    const uFrom = document.getElementById('unitFrom');
    const uTo = document.getElementById('unitTo');
    
    function convertUnit() {
        const val = parseFloat(uIn.value);
        if (isNaN(val)) { uOut.value = ''; return; }
        const fromBase = parseFloat(uFrom.value);
        const toBase = parseFloat(uTo.value);
        const result = (val * fromBase) / toBase;
        uOut.value = result.toFixed(4).replace(/\.0000$/, '');
    }
    
    [uIn, uFrom, uTo].forEach(el => el.addEventListener('input', convertUnit));
    convertUnit();
</script>
''',
    'world-clock.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 40px; text-align: center; max-width: 500px; margin: 0 auto;">
        <select id="tzSelect" style="width: 100%; padding: 12px; margin-bottom: 30px; background: var(--bg-2); border: 1px solid var(--glass-border); color: #fff; border-radius: 8px; font-size: 16px;">
            <option value="Asia/Kathmandu">Kathmandu, Nepal (NPT)</option>
            <option value="America/New_York">New York, USA (EST/EDT)</option>
            <option value="Europe/London">London, UK (GMT/BST)</option>
            <option value="Asia/Tokyo">Tokyo, Japan (JST)</option>
            <option value="Australia/Sydney">Sydney, Australia (AEST)</option>
            <option value="Asia/Dubai">Dubai, UAE (GST)</option>
        </select>
        <div id="clockTime" style="font-size: 64px; font-weight: 800; color: var(--primary-light); font-family: monospace;">--:--:--</div>
        <div id="clockDate" style="color: var(--text-2); font-size: 18px; margin-top: 10px;">Select a timezone</div>
    </div>
</section>
<script>
    const tzSelect = document.getElementById('tzSelect');
    const clockTime = document.getElementById('clockTime');
    const clockDate = document.getElementById('clockDate');
    
    function updateClock() {
        const tz = tzSelect.value;
        const now = new Date();
        clockTime.textContent = now.toLocaleTimeString('en-US', { timeZone: tz, hour12: true });
        clockDate.textContent = now.toLocaleDateString('en-US', { timeZone: tz, weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' });
    }
    
    setInterval(updateClock, 1000);
    tzSelect.addEventListener('change', updateClock);
    updateClock();
</script>
''',
    'weather.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 40px; text-align: center; max-width: 500px; margin: 0 auto;">
        <div style="display: flex; gap: 10px; margin-bottom: 30px;">
            <input type="text" id="cityInput" placeholder="Enter city name (e.g., Kathmandu)" style="flex: 1; padding: 12px; background: rgba(0,0,0,0.2); border: 1px solid var(--glass-border); color: #fff; border-radius: 8px;">
            <button class="translate-btn" id="weatherBtn" style="width: auto; padding: 12px 20px;">Search</button>
        </div>
        <div id="weatherResult" style="display: none; padding: 20px; background: var(--glass); border-radius: 12px;">
            <h3 id="wCity" style="font-size: 24px; margin-bottom: 10px; color: var(--primary-light);">City</h3>
            <div id="wTemp" style="font-size: 48px; font-weight: 800; margin-bottom: 10px;">--°C</div>
            <p id="wDesc" style="color: var(--text-2); text-transform: capitalize;">Clear</p>
        </div>
        <div id="wLoader" style="display: none; color: var(--text-2);"><i class="fas fa-spinner fa-spin"></i> Fetching weather...</div>
    </div>
</section>
<script>
    document.getElementById('weatherBtn').addEventListener('click', async () => {
        const city = document.getElementById('cityInput').value.trim();
        if(!city) return;
        
        const loader = document.getElementById('wLoader');
        const resDiv = document.getElementById('weatherResult');
        loader.style.display = 'block';
        resDiv.style.display = 'none';
        
        try {
            const geoRes = await fetch(https://geocoding-api.open-meteo.com/v1/search?name=&count=1);
            const geoData = await geoRes.json();
            if(!geoData.results) throw new Error("City not found");
            
            const { latitude, longitude, name, country } = geoData.results[0];
            
            const wRes = await fetch(https://api.open-meteo.com/v1/forecast?latitude=&longitude=&current_weather=true);
            const wData = await wRes.json();
            
            document.getElementById('wCity').textContent = ${name}, ;
            document.getElementById('wTemp').textContent = ${wData.current_weather.temperature}°C;
            
            loader.style.display = 'none';
            resDiv.style.display = 'block';
        } catch (e) {
            loader.style.display = 'none';
            alert("Error fetching weather: " + e.message);
        }
    });
</script>
''',
    'currency-converter.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 30px; max-width: 500px; margin: 0 auto;">
        <div style="display: flex; gap: 10px; align-items: center; margin-bottom: 20px;">
            <input type="number" id="currInput" value="1" style="flex: 1; padding: 12px; background: rgba(0,0,0,0.2); border: 1px solid var(--glass-border); color: #fff; border-radius: 5px;">
            <select id="currFrom" style="flex: 1; padding: 12px; background: var(--bg-2); border: 1px solid var(--glass-border); color: #fff; border-radius: 5px;">
                <option value="USD">USD - US Dollar</option>
                <option value="EUR">EUR - Euro</option>
                <option value="GBP">GBP - British Pound</option>
                <option value="INR">INR - Indian Rupee</option>
                <option value="AUD">AUD - Australian Dollar</option>
                <option value="JPY">JPY - Japanese Yen</option>
            </select>
        </div>
        <div style="text-align: center; margin-bottom: 20px;"><i class="fas fa-exchange-alt" style="color: var(--text-3);"></i></div>
        <div style="display: flex; gap: 10px; align-items: center; margin-bottom: 20px;">
            <input type="text" id="currOutput" readonly placeholder="Result" style="flex: 1; padding: 12px; background: rgba(0,0,0,0.2); border: 1px solid var(--glass-border); color: #fff; border-radius: 5px;">
            <select id="currTo" style="flex: 1; padding: 12px; background: var(--bg-2); border: 1px solid var(--glass-border); color: #fff; border-radius: 5px;">
                <option value="EUR">EUR - Euro</option>
                <option value="USD">USD - US Dollar</option>
                <option value="GBP">GBP - British Pound</option>
                <option value="INR" selected>INR - Indian Rupee</option>
                <option value="AUD">AUD - Australian Dollar</option>
                <option value="JPY">JPY - Japanese Yen</option>
            </select>
        </div>
        <button id="convertBtn" class="translate-btn">Convert Currency</button>
    </div>
</section>
<script>
    document.getElementById('convertBtn').addEventListener('click', async () => {
        const amount = document.getElementById('currInput').value;
        const from = document.getElementById('currFrom').value;
        const to = document.getElementById('currTo').value;
        const out = document.getElementById('currOutput');
        
        if (from === to) { out.value = amount; return; }
        
        const btn = document.getElementById('convertBtn');
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Fetching...';
        
        try {
            const res = await fetch(https://api.frankfurter.app/latest?amount=&from=&to=);
            const data = await res.json();
            out.value = data.rates[to];
        } catch (e) {
            alert("Error fetching exchange rates. Please try again later.");
        } finally {
            btn.innerHTML = 'Convert Currency';
        }
    });
</script>
''',
    'calendar.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 20px; text-align: center;">
        <h2 style="font-size: 20px; margin-bottom: 20px;">Nepali Patro (BS & AD)</h2>
        <!-- Using free Nepali Patro embed widget -->
        <iframe src="https://nepalipatro.com.np/widget/calendar" frameborder="0" scrolling="no" marginwidth="0" marginheight="0" style="border:none; overflow:hidden; width:100%; height:800px; border-radius: 10px;" allowtransparency="true"></iframe>
    </div>
</section>
''',
    'youtube-downloader.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 40px; text-align: center; max-width: 600px; margin: 0 auto;">
        <i class="fab fa-youtube" style="font-size: 64px; color: #ef4444; margin-bottom: 20px;"></i>
        <h2 style="font-size: 24px; margin-bottom: 15px;">Download YouTube Videos</h2>
        <p style="color: var(--text-2); margin-bottom: 25px;">Paste your YouTube video link below. We will securely redirect you to our trusted downloading partner to save your video instantly.</p>
        <div style="display: flex; gap: 10px; margin-bottom: 20px;">
            <input type="text" id="ytUrl" placeholder="https://www.youtube.com/watch?v=..." style="flex: 1; padding: 15px; background: rgba(0,0,0,0.2); border: 1px solid var(--glass-border); color: #fff; border-radius: 8px;">
        </div>
        <button id="ytBtn" class="translate-btn" style="background: linear-gradient(135deg, #ef4444 0%, #b91c1c 100%);">
            <i class="fas fa-download"></i> Download Video
        </button>
    </div>
</section>
<script>
    document.getElementById('ytBtn').addEventListener('click', () => {
        const url = document.getElementById('ytUrl').value.trim();
        if(!url.includes('youtube.com') && !url.includes('youtu.be')) {
            alert('Please enter a valid YouTube URL');
            return;
        }
        // Redirect to SSYoutube
        window.open('https://ssyoutube.com/en713/youtube-video-downloader?url=' + encodeURIComponent(url), '_blank');
    });
</script>
''',
    'facebook-downloader.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 40px; text-align: center; max-width: 600px; margin: 0 auto;">
        <i class="fab fa-facebook" style="font-size: 64px; color: #3b5998; margin-bottom: 20px;"></i>
        <h2 style="font-size: 24px; margin-bottom: 15px;">Download Facebook Videos</h2>
        <p style="color: var(--text-2); margin-bottom: 25px;">Paste your Facebook video link below. We will redirect you to a secure downloader to save the video to your device.</p>
        <div style="display: flex; gap: 10px; margin-bottom: 20px;">
            <input type="text" id="fbUrl" placeholder="https://www.facebook.com/watch/?v=..." style="flex: 1; padding: 15px; background: rgba(0,0,0,0.2); border: 1px solid var(--glass-border); color: #fff; border-radius: 8px;">
        </div>
        <button id="fbBtn" class="translate-btn" style="background: linear-gradient(135deg, #3b5998 0%, #1e3a8a 100%);">
            <i class="fas fa-download"></i> Download Video
        </button>
    </div>
</section>
<script>
    document.getElementById('fbBtn').addEventListener('click', () => {
        const url = document.getElementById('fbUrl').value.trim();
        if(!url.includes('facebook.com') && !url.includes('fb.watch')) {
            alert('Please enter a valid Facebook URL');
            return;
        }
        // Redirect to FDown
        window.open('https://fdown.net/download.php?videourl=' + encodeURIComponent(url), '_blank');
    });
</script>
''',
    'pdf-file.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 30px;">
        <div style="text-align: center; margin-bottom: 20px;">
            <p style="color: var(--text-2); margin-bottom: 15px;">Select a PDF file to view it securely in your browser. No files are uploaded to any server.</p>
            <input type="file" id="pdfInput" accept=".pdf" style="padding: 10px; background: var(--glass); color: #fff; border-radius: 5px; border: 1px solid var(--glass-border);">
        </div>
        <div id="pdfViewerContainer" style="display: none; height: 800px; border-radius: 10px; overflow: hidden; border: 1px solid var(--glass-border);">
            <embed id="pdfEmbed" type="application/pdf" width="100%" height="100%">
        </div>
    </div>
</section>
<script>
    document.getElementById('pdfInput').addEventListener('change', function(e) {
        const file = e.target.files[0];
        if(file && file.type === 'application/pdf') {
            const fileURL = URL.createObjectURL(file);
            document.getElementById('pdfEmbed').src = fileURL;
            document.getElementById('pdfViewerContainer').style.display = 'block';
        } else {
            alert('Please select a valid PDF file.');
        }
    });
</script>
''',
    'excel.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 30px;">
        <div style="text-align: center; margin-bottom: 20px;">
            <p style="color: var(--text-2); margin-bottom: 15px;">Select an Excel (.xlsx) or CSV file to view it in your browser.</p>
            <input type="file" id="excelInput" accept=".xlsx, .xls, .csv" style="padding: 10px; background: var(--glass); color: #fff; border-radius: 5px; border: 1px solid var(--glass-border);">
        </div>
        <div style="overflow-x: auto;">
            <table id="excelTable" style="width: 100%; border-collapse: collapse; font-size: 14px; text-align: left;">
                <!-- Table will be generated here -->
            </table>
        </div>
    </div>
</section>
<!-- Include SheetJS -->
<script src="https://cdn.sheetjs.com/xlsx-latest/package/dist/xlsx.full.min.js"></script>
<script>
    document.getElementById('excelInput').addEventListener('change', function(e) {
        const file = e.target.files[0];
        if(!file) return;
        
        const reader = new FileReader();
        reader.onload = function(e) {
            const data = new Uint8Array(e.target.result);
            const workbook = XLSX.read(data, {type: 'array'});
            
            const firstSheetName = workbook.SheetNames[0];
            const worksheet = workbook.Sheets[firstSheetName];
            const html = XLSX.utils.sheet_to_html(worksheet);
            
            const tableContainer = document.getElementById('excelTable');
            tableContainer.innerHTML = html;
            
            const table = tableContainer.querySelector('table');
            if(table) {
                table.style.width = '100%';
                table.style.borderCollapse = 'collapse';
                const cells = table.querySelectorAll('td, th');
                cells.forEach(c => {
                    c.style.border = '1px solid var(--glass-border)';
                    c.style.padding = '8px';
                    c.style.color = 'var(--text-1)';
                });
            }
        };
        reader.readAsArrayBuffer(file);
    });
</script>
''',
    'pdf-converter.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 40px; text-align: center; max-width: 500px; margin: 0 auto;">
        <h2 style="font-size: 20px; margin-bottom: 15px;">Convert Image to PDF</h2>
        <p style="color: var(--text-2); margin-bottom: 25px;">Select an image (JPG, PNG) and instantly convert it into a downloadable PDF document securely.</p>
        <input type="file" id="imgToPdfInput" accept="image/png, image/jpeg" style="margin-bottom: 20px; padding: 10px; background: var(--glass); color: #fff; border-radius: 5px; border: 1px solid var(--glass-border);">
        <br>
        <button id="convertPdfBtn" class="translate-btn" style="max-width: 250px; margin: 0 auto; display: none;">
            <i class="fas fa-file-pdf"></i> Download PDF
        </button>
    </div>
</section>
<!-- Include jsPDF -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
<script>
    const imgInput = document.getElementById('imgToPdfInput');
    const convertBtn = document.getElementById('convertPdfBtn');
    let uploadedImage = null;

    imgInput.addEventListener('change', function(e) {
        if(e.target.files[0]) {
            uploadedImage = e.target.files[0];
            convertBtn.style.display = 'flex';
        }
    });

    convertBtn.addEventListener('click', function() {
        if(!uploadedImage) return;
        
        const reader = new FileReader();
        reader.onload = function(e) {
            const imgData = e.target.result;
            const pdf = new jspdf.jsPDF();
            
            pdf.addImage(imgData, 'JPEG', 15, 40, 180, 160);
            pdf.save("converted_document.pdf");
        };
        reader.readAsDataURL(uploadedImage);
    });
</script>
''',
    'pdf-tool.html': '''
<section class="content-section">
    <div class="translator-card" style="padding: 40px; text-align: center; max-width: 500px; margin: 0 auto;">
        <h2 style="font-size: 20px; margin-bottom: 15px;">Merge PDFs</h2>
        <p style="color: var(--text-2); margin-bottom: 25px;">Select multiple PDF files to combine them into a single PDF document natively in your browser.</p>
        <input type="file" id="mergePdfInput" accept=".pdf" multiple style="margin-bottom: 20px; padding: 10px; background: var(--glass); color: #fff; border-radius: 5px; border: 1px solid var(--glass-border);">
        <br>
        <button id="mergeBtn" class="translate-btn" style="max-width: 250px; margin: 0 auto; display: none;">
            <i class="fas fa-object-group"></i> Merge PDFs
        </button>
        <p id="mergeStatus" style="margin-top: 15px; color: var(--primary-light);"></p>
    </div>
</section>
<!-- Include pdf-lib -->
<script src="https://unpkg.com/pdf-lib/dist/pdf-lib.min.js"></script>
<script>
    const mergeInput = document.getElementById('mergePdfInput');
    const mergeBtn = document.getElementById('mergeBtn');
    const mergeStatus = document.getElementById('mergeStatus');

    mergeInput.addEventListener('change', function(e) {
        if(e.target.files.length > 1) {
            mergeBtn.style.display = 'flex';
        } else if(e.target.files.length === 1) {
            alert('Please select at least 2 PDF files to merge.');
            mergeBtn.style.display = 'none';
        }
    });

    mergeBtn.addEventListener('click', async function() {
        const files = mergeInput.files;
        if(files.length < 2) return;
        
        mergeStatus.textContent = "Merging... please wait.";
        
        try {
            const mergedPdf = await PDFLib.PDFDocument.create();
            
            for(let i = 0; i < files.length; i++) {
                const arrayBuffer = await files[i].arrayBuffer();
                const pdf = await PDFLib.PDFDocument.load(arrayBuffer);
                const copiedPages = await mergedPdf.copyPages(pdf, pdf.getPageIndices());
                copiedPages.forEach((page) => mergedPdf.addPage(page));
            }
            
            const mergedPdfFile = await mergedPdf.save();
            const blob = new Blob([mergedPdfFile], { type: 'application/pdf' });
            const url = URL.createObjectURL(blob);
            
            const a = document.createElement('a');
            a.href = url;
            a.download = 'Merged_Document.pdf';
            a.click();
            
            mergeStatus.textContent = "Merged successfully!";
        } catch(e) {
            mergeStatus.textContent = "Error merging PDFs.";
            console.error(e);
        }
    });
</script>
'''
}

for filename, html_content in tools_logic.items():
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
            
        pattern = re.compile(r'<section class=\"content-section\">.*?</section>', re.DOTALL)
        
        new_content = pattern.sub(html_content, content, count=1)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(new_content)
            
        print(f"Successfully implemented logic for {filename}")
    except Exception as e:
        print(f"Error processing {filename}: {e}")

