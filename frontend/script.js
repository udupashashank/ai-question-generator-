// Frontend JavaScript - Connects to Backend API
const API_BASE_URL = (window.location.protocol === 'file:') ? 'http://localhost:5001/api' : '/api';
const BACKEND_STATUS_INTERVAL_MS = 5000;

document.addEventListener('DOMContentLoaded', function() {
    console.log('🚀 Frontend loaded, connecting to enhanced backend...');
    
    initializeSlider();
    initializeTextAreas();
    initializeFileUploads();
    initializeFormValidation();
    initializeGenerateButton();
    checkBackendStatus();
});

function initializeSlider() {
    const slider = document.getElementById('numQuestions');
    const display = document.getElementById('numQuestionsValue');

    if (slider && display) {
        function updateSliderValue() {
            display.textContent = slider.value;
        }

        slider.addEventListener('input', updateSliderValue);
        slider.addEventListener('change', updateSliderValue);
        updateSliderValue();
        console.log('✅ Slider initialized');
    }
}

function initializeTextAreas() {
    const syllabusText = document.getElementById('syllabusText');
    const sampleText = document.getElementById('sampleText');
    const textbookText = document.getElementById('textbookText');
    if (syllabusText) {
        syllabusText.addEventListener('input', handleSyllabusInput);
        syllabusText.addEventListener('paste', () => setTimeout(handleSyllabusInput, 10));
    }

    if (sampleText) {
        sampleText.addEventListener('input', handleSampleInput);
        sampleText.addEventListener('paste', () => setTimeout(handleSampleInput, 10));
    }

    if (textbookText) {
        textbookText.addEventListener('input', handleTextbookInput);
        textbookText.addEventListener('paste', () => setTimeout(handleTextbookInput, 10));
    }

    console.log('✅ Text areas initialized');
}

function handleSyllabusInput() {
    const syllabusText = document.getElementById('syllabusText');
    const syllabusCount = document.getElementById('syllabusCharCount');

    if (syllabusText && syllabusCount) {
        const length = syllabusText.value.length;
        syllabusCount.textContent = length.toLocaleString();
        updateFormValidation();
    }
}

function handleSampleInput() {
    const sampleText = document.getElementById('sampleText');
    const sampleCount = document.getElementById('sampleCharCount');

    if (sampleText && sampleCount) {
        const length = sampleText.value.length;
        sampleCount.textContent = length.toLocaleString();
    }
}

function handleTextbookInput() {
    const textbookText = document.getElementById('textbookText');
    const textbookCount = document.getElementById('textbookCharCount');

    if (textbookText && textbookCount) {
        const length = textbookText.value.length;
        textbookCount.textContent = length.toLocaleString();
        updateFormValidation();
    }
}

function initializeFormValidation() {
    const checkboxes = document.querySelectorAll('input[name="questionType"]');
    const radios = document.querySelectorAll('input[name="difficulty"]');

    checkboxes.forEach(checkbox => {
        checkbox.addEventListener('change', updateFormValidation);
    });

    radios.forEach(radio => {
        radio.addEventListener('change', updateFormValidation);
    });

    updateFormValidation();
    console.log('✅ Form validation initialized');
}

function updateFormValidation() {
    const syllabusText = document.getElementById('syllabusText');
    const generateBtn = document.getElementById('generateBtn');
    const buttonSpan = generateBtn ? generateBtn.querySelector('span') : null;

    const textbookText = document.getElementById('textbookText');
    // allow generation if either syllabus or textbook content exists
    const hasContent = (syllabusText && syllabusText.value.trim().length > 0) || (textbookText && textbookText.value.trim().length > 0);

    if (generateBtn) {
        generateBtn.disabled = !hasContent;

        if (buttonSpan) {
            if (!hasContent) {
                buttonSpan.textContent = 'Add Syllabus or Textbook Content';
            } else {
                buttonSpan.textContent = 'Generate Bloom\'s Taxonomy Questions';
            }
        }
    }
}

function initializeFileUploads() {
    const syllabusFileInput = document.getElementById('syllabusFile');
    const sampleFileInput = document.getElementById('sampleFile');
    const textbookFileInput = document.getElementById('textbookFile');

    if (syllabusFileInput) {
        syllabusFileInput.addEventListener('change', function () {
            handleFileUpload(this, 'syllabus');
        });
        console.log('✅ Syllabus file input initialized');
    }

    if (sampleFileInput) {
        sampleFileInput.addEventListener('change', function () {
            handleFileUpload(this, 'sample');
        });
        console.log('✅ Sample file input initialized');
    }

    if (textbookFileInput) {
        textbookFileInput.addEventListener('change', function () {
            handleFileUpload(this, 'textbook');
        });
        console.log('✅ Textbook file input initialized');
    }
}

async function handleFileUpload(input, type) {
    const file = input.files[0];
    if (!file) return;

    console.log(`📁 File selected: ${file.name} (${type})`);
    console.log(`📁 File size: ${file.size} bytes`);
    console.log(`📁 File type: ${file.type}`);
    console.log(`📁 API_BASE_URL: ${API_BASE_URL}`);

    let infoId, uploadId;
    if (type === 'syllabus') {
        infoId = 'syllabusInfo';
        uploadId = 'syllabusUpload';
    } else if (type === 'sample') {
        infoId = 'sampleInfo';
        uploadId = 'sampleUpload';
    } else if (type === 'textbook') {
        infoId = 'textbookInfo';
        uploadId = 'textbookUpload';
    } else {
        infoId = 'sampleInfo';
        uploadId = 'sampleUpload';
    }
    showFileInfo(infoId, uploadId, file);

    showNotification('📄 Processing file...', 'info');

    try {
        if (file.name.toLowerCase().endsWith('.pdf')) {
            console.log('📄 Processing PDF file...');
            const formData = new FormData();
            formData.append('file', file);
            formData.append('type', type);

            console.log(`🌐 Fetching: ${API_BASE_URL}/upload`);
            const response = await fetch(`${API_BASE_URL}/upload`, {
                method: 'POST',
                body: formData,
                mode: 'cors'
            });

            console.log('Upload response status:', response.status);
            console.log('Upload response ok:', response.ok);

            if (response.ok) {
                const result = await response.json();
                if (result.success) {
                    let textareaId = 'sampleText';
                    if (type === 'syllabus') textareaId = 'syllabusText';
                    if (type === 'textbook') textareaId = 'textbookText';
                    const textarea = document.getElementById(textareaId);

                    if (textarea) {
                        textarea.value = result.content;
                        if (type === 'syllabus') {
                            handleSyllabusInput();
                        } else if (type === 'textbook') {
                            handleTextbookInput();
                        } else {
                            handleSampleInput();
                        }
                        showNotification(`✅ PDF processed: ${result.content.length} characters extracted`, 'success');
                    }
                } else {
                    throw new Error(result.error || 'Failed to process PDF');
                }
            } else {
                throw new Error(`HTTP ${response.status}: Failed to upload file`);
            }
        } else {
            const reader = new FileReader();
            reader.onload = function (e) {
                const content = e.target.result;
                let textareaId = 'sampleText';
                if (type === 'syllabus') textareaId = 'syllabusText';
                if (type === 'textbook') textareaId = 'textbookText';
                const textarea = document.getElementById(textareaId);

                if (textarea) {
                    textarea.value = content;
                    if (type === 'syllabus') {
                        handleSyllabusInput();
                    } else if (type === 'textbook') {
                        handleTextbookInput();
                    } else {
                        handleSampleInput();
                    }
                    showNotification(`✅ Text file loaded: ${content.length} characters`, 'success');
                }
            };
            reader.onerror = function () {
                showNotification('❌ Error reading file', 'error');
            };
            reader.readAsText(file);
        }
    } catch (error) {
        console.error('File upload error:', error);
        showNotification(`❌ File upload failed: ${error.message}`, 'error');

        const fileInfo = document.getElementById(infoId);
        const uploadArea = document.getElementById(uploadId);
        if (fileInfo) fileInfo.style.display = 'none';
        if (uploadArea) uploadArea.style.display = 'block';
        input.value = '';
    }
}

function showFileInfo(infoId, uploadId, file) {
    const fileInfo = document.getElementById(infoId);
    const uploadArea = document.getElementById(uploadId);

    if (fileInfo && uploadArea) {
        const fileName = fileInfo.querySelector('.file-name');
        const fileSize = fileInfo.querySelector('.file-size');

        if (fileName) fileName.textContent = file.name;
        if (fileSize) fileSize.textContent = formatFileSize(file.size);

        fileInfo.style.display = 'flex';
        uploadArea.style.display = 'none';
    }
}

function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

function removeSyllabusFile() {
    const fileInfo = document.getElementById('syllabusInfo');
    const uploadArea = document.getElementById('syllabusUpload');
    if (fileInfo) fileInfo.style.display = 'none';
    if (uploadArea) uploadArea.style.display = 'block';
    updateFormValidation();
}

function removeSampleFile() {
    const fileInfo = document.getElementById('sampleInfo');
    const uploadArea = document.getElementById('sampleUpload');
    if (fileInfo) fileInfo.style.display = 'none';
    if (uploadArea) uploadArea.style.display = 'block';
}

function removeTextbookFile() {
    const fileInfo = document.getElementById('textbookInfo');
    const uploadArea = document.getElementById('textbookUpload');
    if (fileInfo) fileInfo.style.display = 'none';
    if (uploadArea) uploadArea.style.display = 'block';
    updateFormValidation();
}

function initializeGenerateButton() {
    const generateBtn = document.getElementById('generateBtn');
    if (generateBtn) {
        generateBtn.addEventListener('click', handleGenerate);
        console.log('✅ Generate button initialized');
    }
}

async function handleGenerate() {
    const generateBtn = document.getElementById('generateBtn');
    if (!generateBtn || generateBtn.disabled) return;

    console.log('🚀 Starting question generation...');

    const loadingOverlay = document.getElementById('loadingOverlay');
    if (loadingOverlay) loadingOverlay.style.display = 'flex';

    generateBtn.disabled = true;
    const originalText = generateBtn.querySelector('span')?.textContent || 'Generate Questions';
    if (generateBtn.querySelector('span')) {
        generateBtn.querySelector('span').textContent = 'Generating...';
    }

    try {
        const formData = collectFormData();
        console.log('📋 Sending to backend:', formData);

        const response = await fetch(`${API_BASE_URL}/generate`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(formData)
        });

        if (response.ok) {
            const result = await response.json();
            if (result.success) {
                displayResults({ modelQuestionPaper: result.questions });
                showNotification('✅ Questions generated successfully!', 'success');
            } else {
                throw new Error(result.error || 'Backend error');
            }
        } else {
            throw new Error(`HTTP ${response.status}: Backend connection failed`);
        }

    } catch (error) {
        console.error('Generation error:', error);
        showNotification('❌ Error: ' + error.message, 'error');
    } finally {
        if (loadingOverlay) loadingOverlay.style.display = 'none';
        generateBtn.disabled = false;
        if (generateBtn.querySelector('span')) {
            generateBtn.querySelector('span').textContent = originalText;
        }
        updateFormValidation();
    }
}

function collectFormData() {
    const numQuestions = document.getElementById('numQuestions')?.value || 12;
    const syllabusText = document.getElementById('syllabusText')?.value || '';
    const sampleText = document.getElementById('sampleText')?.value || '';
    const textbookText = document.getElementById('textbookText')?.value || '';
    const courseCode = document.getElementById('courseCode')?.value || 'BCG501';
    const subjectName = document.getElementById('subjectName')?.value || 'Software Engineering & Project Management';

    const difficulty = document.querySelector('input[name="difficulty"]:checked')?.value || 'mixed';

    return {
        numQuestions: parseInt(numQuestions),
        difficulty,
        syllabusContent: syllabusText.trim(),
        sampleContent: sampleText.trim(),
        textbookContent: textbookText.trim(),
        courseCode: courseCode.trim(),
        subjectName: subjectName.trim()
    };
}

function formatQuestionsAsTable(questions) {
    // Debug: log input length
    console.log('📊 Formatting questions, length:', questions.length);
    
    // Add college header with logo
    let html = `
        <div style="text-align: center; margin-bottom: 30px; padding: 20px; border-bottom: 2px solid #6B1C4A;">
            <div style="display: flex; justify-content: space-between; align-items: center; max-width: 1000px; margin: 0 auto;">
                <div style="flex: 0 0 100px;">
                    <img src="logo.png" alt="College Logo" style="width: 80px; height: 80px; object-fit: contain;" 
                         onerror="console.error('Logo not found'); this.style.display='none'">
                </div>
                <div style="text-align: center; flex: 1;">
                    <h2 style="margin: 0; color: #6B1C4A; font-size: 24px;">Shri Madhwa Vadiraja Institute of Technology and Management</h2>
                    <p style="margin: 5px 0; color: #666;">Udupi, Karnataka - 574115</p>
                </div>
                <div style="flex: 0 0 100px;">
                    <!-- Right side spacer for balance -->
                </div>
            </div>
        </div>
    `;
    
    // Extract course info from questions
    const lines = questions.split('\n');
    let courseCode = 'BCG501';
    let subjectName = 'Model Question Paper';
    
    for (let line of lines) {
        if (line.includes('Model Question Paper')) {
            const parts = line.trim().split('-');
            if (parts.length >= 2) {
                courseCode = parts[0].trim();
                subjectName = parts.slice(1).join('-').trim();
            }
        }
    }
    
    console.log('📊 Total lines to parse:', lines.length);
    
    html += `
        <div style="text-align: center; margin-bottom: 20px;">
            <h3 style="margin: 5px 0; color: #6B1C4A;">${courseCode}</h3>
            <h4 style="margin: 5px 0; color: #333;">Model Question Paper - ${subjectName}</h4>
            <p style="margin: 5px 0; color: #666;">Time: 03 Hours &nbsp;&nbsp;&nbsp;&nbsp; Max. Marks: 100</p>
        </div>
    `;
    
    // Parse questions and create table
    html += `
        <table style="width: 100%; border-collapse: collapse; margin: 20px 0; font-family: 'Times New Roman', serif;">
            <thead>
                <tr style="background-color: #6B1C4A; color: white;">
                    <th style="border: 1px solid #ddd; padding: 12px; text-align: center; width: 8%;">Q.No</th>
                    <th style="border: 1px solid #ddd; padding: 12px; text-align: center; width: 5%;">Part</th>
                    <th style="border: 1px solid #ddd; padding: 12px; text-align: left; width: 52%;">Question</th>
                    <th style="border: 1px solid #ddd; padding: 12px; text-align: center; width: 15%;">Module</th>
                    <th style="border: 1px solid #ddd; padding: 12px; text-align: center; width: 10%;">BL</th>
                    <th style="border: 1px solid #ddd; padding: 12px; text-align: center; width: 10%;">Marks</th>
                </tr>
            </thead>
            <tbody>
    `;
    
    let currentModule = '';
    let rowCount = 0;
    let parseCount = 0;
    
    for (let line of lines) {
        line = line.trim();
        
        // Skip empty lines and typical headers
        if (!line || 
            line.includes('Time:') || 
            line.includes('Max. Marks') || 
            line.includes('Note:') || 
            line.includes('STRICT') || 
            line.includes('Difficulty') || 
            line.includes("Bloom's") ||
            line.includes('Q.No') ||  // Skip table header row
            line.includes('Part') ||  // Header row contains "Part"
            (line.includes('Question') && line.includes('Module'))) {  // Skip if looks like header
            continue;
        }
        
        // Detect module header lines that contain "Module-X" and "| BL"
        if (line.includes('Module-') && line.includes('| BL')) {
            const match = line.match(/Module-\d+/);
            if (match) {
                currentModule = match[0];
                console.log(`📝 Found module: ${currentModule}`);
            }
            continue;
        }
        
        // Handle OR separator (exact match)
        if (line === 'OR') {
            html += `<tr><td colspan="6" style="border: 1px solid #ddd; padding: 8px; text-align: center; background-color: #f0f0f0; font-weight: bold; color: #6B1C4A;">OR</td></tr>`;
            continue;
        }
        
        // Parse question lines by splitting on pipes
        if (line.includes('|')) {
            const parts = line.split('|').map(p => p.trim());
            
            console.log(`📋 Line has ${parts.length} parts: [${parts.map(p => p.substring(0,15)).join(' | ')}]`);
            
            // Main Q line: Q.01 | a | question text | L2 | 07
            if (parts.length >= 5 && parts[0].match(/^Q\.\d/)) {
                const qNum = parts[0].replace(/Q\./, '');
                const part = parts[1];
                const question = parts[2];
                const bloom = parts[3];
                const marks = parts[4];
                
                console.log(`✅ Q.${qNum}|${part} -> ${question.substring(0, 30)}... | ${bloom} | ${marks}`);
                parseCount++;
                
                const bgColor = rowCount % 2 === 0 ? '#f9f9f9' : 'white';
                html += `<tr style="background-color: ${bgColor};">
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center; font-weight: bold;">${qNum}</td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center;">${part}</td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: left;">${question}</td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center;">${currentModule}</td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center;">${bloom}</td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center;">${marks}</td>
                </tr>`;
                rowCount++;
            }
            // Continuation lines: empty/spaces | b | question text | L3 | 08
            else if (parts.length >= 5 && parts[0].length <= 2 && ['a', 'b', 'c'].includes(parts[1])) {
                const part = parts[1];
                const question = parts[2];
                const bloom = parts[3];
                const marks = parts[4];
                
                console.log(`✅ continuation |${part} -> ${question.substring(0, 30)}... | ${bloom} | ${marks}`);
                parseCount++;
                
                const bgColor = rowCount % 2 === 0 ? '#f9f9f9' : 'white';
                html += `<tr style="background-color: ${bgColor};">
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center;"></td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center;">${part}</td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: left;">${question}</td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center;">${currentModule}</td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center;">${bloom}</td>
                    <td style="border: 1px solid #ddd; padding: 10px; text-align: center;">${marks}</td>
                </tr>`;
                rowCount++;
            }
        }
    }
    
    console.log(`📊 Parse complete: ${parseCount} rows, table has ${rowCount} rows`);
    
    html += `
            </tbody>
        </table>
    `;
    
    // Fallback: if no rows were parsed, show raw content
    if (parseCount === 0) {
        console.warn('⚠️ No questions parsed! Showing raw content as fallback...');
        html += `
            <div style="margin: 20px 0; padding: 20px; background-color: #fff3cd; border: 1px solid #ffc107; border-radius: 4px;">
                <p style="color: #856404; margin: 0;">⚠️ Parser could not format questions. Raw content below:</p>
                <pre style="margin-top: 10px; background: white; padding: 10px; border-radius: 4px; overflow-x: auto; font-size: 12px;">
${escapeHtml(questions.substring(0, 2000))}
                </pre>
            </div>
        `;
    }
    
    // Add note at bottom
    html += `
        <div style="margin-top: 20px; padding: 15px; background-color: #f0f0f0; border-left: 4px solid #6B1C4A;">
            <p style="margin: 0; font-weight: bold;">Note: Answer any FIVE full questions, choosing at least ONE question from each MODULE.</p>
        </div>
    `;
    
    return html;
}

function displayResults(payload) {
    const resultsContent = document.getElementById('resultsContent');
    const resultsSection = document.getElementById('resultsSection');

    if (!resultsContent || !resultsSection) return;

    // payload can be { modelQuestionPaper: string, syllabusCopy?: string }
    const modelPaper = payload.modelQuestionPaper || '';

    let html = '';
    html += formatQuestionsAsTable(modelPaper);

    resultsContent.innerHTML = html;
    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth' });

    setupResultButtons();
    console.log('✅ Results displayed (model question paper)');
}

function escapeHtml(text) {
    if (!text) return '';
    return text.replace(/[&<>"']/g, function (m) {
        return ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":"&#39;"})[m];
    });
}

function setupResultButtons() {
    const copyBtn = document.getElementById('copyBtn');
    const downloadBtn = document.getElementById('downloadBtn');
    const downloadWordBtn = document.getElementById('downloadWordBtn');
    const printBtn = document.getElementById('printBtn');

    if (copyBtn) {
        copyBtn.onclick = function () {
            const text = document.getElementById('resultsContent')?.textContent || '';
            navigator.clipboard.writeText(text).then(() => {
                showNotification('📋 Copied to clipboard!', 'success');
            }).catch(() => {
                showNotification('❌ Failed to copy to clipboard', 'error');
            });
        };
    }

    if (downloadBtn) {
        downloadBtn.onclick = function () {
            const text = document.getElementById('resultsContent')?.textContent || '';
            const courseCode = document.getElementById('courseCode')?.value || 'BCG501';
            const timestamp = new Date().toISOString().slice(0, 10);
            
            const blob = new Blob([text], { type: 'text/plain' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `${courseCode}_Questions_${timestamp}.txt`;
            a.click();
            URL.revokeObjectURL(url);
            showNotification('💾 TXT file downloaded!', 'success');
        };
    }

    if (downloadWordBtn) {
        downloadWordBtn.onclick = function () {
            const text = document.getElementById('resultsContent')?.textContent || '';
            const courseCode = document.getElementById('courseCode')?.value || 'BCG501';
            const timestamp = new Date().toISOString().slice(0, 10);
            
            // Create HTML content for Word document
            const htmlContent = `
                <html>
                <head>
                    <meta charset="utf-8">
                    <title>${courseCode} Question Paper</title>
                    <style>
                        body { font-family: 'Times New Roman', serif; margin: 1in; }
                        pre { font-family: 'Times New Roman', serif; white-space: pre-wrap; }
                        .header { text-align: center; margin-bottom: 20px; }
                    </style>
                </head>
                <body>
                    <div class="header">
                        <h2>AI Generated Question Paper</h2>
                        <p>Generated on: ${new Date().toLocaleDateString()}</p>
                    </div>
                    <pre>${text}</pre>
                </body>
                </html>
            `;
            
            const blob = new Blob([htmlContent], { type: 'application/msword' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `${courseCode}_Questions_${timestamp}.doc`;
            a.click();
            URL.revokeObjectURL(url);
            showNotification('📄 Word document downloaded!', 'success');
        };
    }

    if (printBtn) {
        printBtn.onclick = function () {
            const text = document.getElementById('resultsContent')?.textContent || '';
            const courseCode = document.getElementById('courseCode')?.value || 'BCG501';
            
            // Create a new window for printing
            const printWindow = window.open('', '_blank');
            printWindow.document.write(`
                <html>
                <head>
                    <title>${courseCode} Question Paper</title>
                    <style>
                        body { font-family: 'Times New Roman', serif; margin: 1in; }
                        pre { font-family: 'Times New Roman', serif; white-space: pre-wrap; }
                        @media print { body { margin: 0.5in; } }
                    </style>
                </head>
                <body>
                    <pre>${text}</pre>
                </body>
                </html>
            `);
            printWindow.document.close();
            printWindow.print();
            showNotification('🖨️ Print dialog opened!', 'info');
        };
    }
}

async function checkBackendStatus() {
    const statusElement = document.getElementById('backendStatus');
    const statusText = document.getElementById('statusText');

    if (!statusElement || !statusText) return;

    try {
        statusElement.className = 'status-indicator checking';
        statusText.textContent = 'Checking backend...';

        const response = await fetch(`${API_BASE_URL}/status`, { cache: 'no-store', mode: 'cors' });

        if (response.ok) {
            const data = await response.json();
            statusElement.className = 'status-indicator connected';

            let statusMessage = 'Backend connected';
            if (data.api_key === 'configured' && data.generator === 'available') {
                statusMessage += ' (AI Ready)';
            } else if (data.api_key === 'missing') {
                statusMessage += ' (API Key Missing)';
            } else {
                statusMessage += ' (Fallback Mode)';
            }

            statusText.textContent = statusMessage;
            console.log('✅ Backend connected:', data);
        } else {
            statusElement.className = 'status-indicator error';
            statusText.textContent = `Backend offline (HTTP ${response.status})`;
            console.error('❌ Backend connection failed:', response.status, response.statusText);
        }
    } catch (error) {
        statusElement.className = 'status-indicator error';
        statusText.textContent = `Backend offline (${error.message})`;
        console.error('❌ Backend connection failed:', error);
    }
}

// Re-check status every few seconds to recover automatically if backend appears later.
setInterval(checkBackendStatus, BACKEND_STATUS_INTERVAL_MS);

function showNotification(message, type = 'info') {
    const colors = {
        success: '#4CAF50',
        error: '#f44336',
        warning: '#ff9800',
        info: '#2196F3'
    };

    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${colors[type] || colors.info};
        color: white;
        padding: 15px 20px;
        border-radius: 8px;
        z-index: 1000;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        font-weight: 500;
        max-width: 300px;
    `;
    notification.textContent = message;

    document.body.appendChild(notification);

    setTimeout(() => {
        if (notification.parentNode) {
            notification.parentNode.removeChild(notification);
        }
    }, 4000);
}

function switchTab(tabName) {
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });

    const selectedBtn = document.querySelector(`[data-tab="${tabName}"]`);
    const selectedContent = document.getElementById(`${tabName}-tab`);

    if (selectedBtn) selectedBtn.classList.add('active');
    if (selectedContent) selectedContent.classList.add('active');
}