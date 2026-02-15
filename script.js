// AI Question Generator - Fixed JavaScript
console.log('🚀 Starting AI Question Generator...');

// API Configuration
const API_BASE_URL = window.location.origin; // Use current origin (http://localhost:5000)
console.log('📡 API Base URL:', API_BASE_URL);

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', function () {
    console.log('🔧 DOM loaded, setting up all components...');

    // Initialize all components
    initializeSlider();
    initializeTextAreas();
    initializeFileUploads();
    initializeFormValidation();
    initializeGenerateButton();
    checkBackendStatus();

    console.log('✅ All components initialized successfully');
});

// Initialize slider functionality - FIXED
function initializeSlider() {
    const slider = document.getElementById('numQuestions');
    const display = document.getElementById('numQuestionsValue');

    console.log('🔧 Setting up slider:', slider, display);

    if (slider && display) {
        // Clear any existing handlers
        slider.oninput = null;
        slider.onchange = null;

        // Force enable the slider
        slider.disabled = false;
        slider.style.pointerEvents = 'auto';
        slider.style.opacity = '1';

        // Primary event handler
        function updateSliderValue() {
            display.textContent = slider.value;
            console.log('📊 Slider value updated:', slider.value);
        }

        // Multiple event listeners for maximum compatibility
        slider.addEventListener('input', updateSliderValue);
        slider.addEventListener('change', updateSliderValue);
        slider.addEventListener('mousemove', function () {
            if (this === document.activeElement) {
                updateSliderValue();
            }
        });

        // Set initial value
        updateSliderValue();

        console.log('✅ Slider initialized - current value:', slider.value);
    } else {
        console.error('❌ Slider elements not found!');
    }
}

// Initialize text areas - FIXED for sample questions
function initializeTextAreas() {
    const syllabusText = document.getElementById('syllabusText');
    const sampleText = document.getElementById('sampleText');

    console.log('🔧 Setting up text areas:', syllabusText, sampleText);

    // Setup syllabus textarea
    if (syllabusText) {
        setupTextArea(syllabusText, 'syllabusCharCount', handleSyllabusInput, 'syllabus');
    } else {
        console.error('❌ Syllabus textarea not found!');
    }

    // Setup sample textarea - THIS WAS THE ISSUE
    if (sampleText) {
        setupTextArea(sampleText, 'sampleCharCount', handleSampleInput, 'sample');
    } else {
        console.error('❌ Sample textarea not found!');
    }

    // Textbook textarea (optional)
    if (textbookText) {
        setupTextArea(textbookText, 'textbookCharCount', handleTextbookInput, 'textbook');
    }
}

function setupTextArea(textarea, counterId, inputHandler, type) {
    // Force enable the textarea
    textarea.disabled = false;
    textarea.readOnly = false;
    textarea.style.pointerEvents = 'auto';
    textarea.style.opacity = '1';

    // Remove any existing event listeners
    textarea.removeEventListener('input', inputHandler);
    textarea.removeEventListener('keyup', inputHandler);
    textarea.removeEventListener('paste', inputHandler);

    // Add comprehensive event listeners
    textarea.addEventListener('input', inputHandler);
    textarea.addEventListener('keyup', inputHandler);
    textarea.addEventListener('paste', function () {
        setTimeout(inputHandler, 10);
    });
    textarea.addEventListener('keydown', inputHandler);
    textarea.addEventListener('change', inputHandler);

    // Debug event listeners
    textarea.addEventListener('focus', function () {
        console.log(`✅ ${type} textarea focused - ready for input!`);
    });

    textarea.addEventListener('click', function () {
        console.log(`✅ ${type} textarea clicked`);
    });

    // Initial character count update
    inputHandler();

    console.log(`✅ ${type} textarea setup complete`);
}

function handleSyllabusInput() {
    const syllabusText = document.getElementById('syllabusText');
    const syllabusCount = document.getElementById('syllabusCharCount');

    if (syllabusText && syllabusCount) {
        const length = syllabusText.value.length;
        syllabusCount.textContent = length.toLocaleString();
        console.log('📝 Syllabus text updated - length:', length);
        updateFormValidation();
    }
}

function handleSampleInput() {
    const sampleText = document.getElementById('sampleText');
    const sampleCount = document.getElementById('sampleCharCount');

    if (sampleText && sampleCount) {
        const length = sampleText.value.length;
        sampleCount.textContent = length.toLocaleString();
        console.log('📝 Sample text updated - length:', length);
    }
}

function handleTextbookInput() {
    const textbookText = document.getElementById('textbookText');
    const textbookCount = document.getElementById('textbookCharCount');

    if (textbookText && textbookCount) {
        const length = textbookText.value.length;
        textbookCount.textContent = length.toLocaleString();
        console.log('📝 Textbook text updated - length:', length);
        updateFormValidation();
    }
}

// Initialize form validation
function initializeFormValidation() {
    const checkboxes = document.querySelectorAll('input[name="questionType"]');
    const radios = document.querySelectorAll('input[name="difficulty"]');

    console.log('🔧 Setting up form validation - checkboxes:', checkboxes.length, 'radios:', radios.length);

    checkboxes.forEach(checkbox => {
        checkbox.addEventListener('change', updateFormValidation);
    });

    radios.forEach(radio => {
        radio.addEventListener('change', updateFormValidation);
    });

    // Initial validation
    updateFormValidation();
    console.log('✅ Form validation initialized');
}

function updateFormValidation() {
    const syllabusText = document.getElementById('syllabusText');
    const generateBtn = document.getElementById('generateBtn');
    const buttonSpan = generateBtn ? generateBtn.querySelector('span') : null;

    const textbookText = document.getElementById('textbookText');
    // allow generate when either syllabus or textbook content present
    const hasContent = (syllabusText && syllabusText.value.trim().length > 0) || (textbookText && textbookText.value.trim().length > 0);
    const selectedTypes = document.querySelectorAll('input[name="questionType"]:checked');
    const hasQuestionTypes = selectedTypes.length > 0;

    if (generateBtn) {
        const isValid = hasContent && hasQuestionTypes;
        generateBtn.disabled = !isValid;

        if (buttonSpan) {
            if (!hasContent) {
                buttonSpan.textContent = 'Add Syllabus Content';
            } else if (!hasQuestionTypes) {
                buttonSpan.textContent = 'Select Question Types';
            } else {
                buttonSpan.textContent = 'Generate Questions';
            }
        }
    }
}

// Initialize generate button
function initializeGenerateButton() {
    const generateBtn = document.getElementById('generateBtn');

    if (generateBtn) {
        generateBtn.addEventListener('click', handleGenerate);
        console.log('✅ Generate button initialized');
    } else {
        console.error('❌ Generate button not found!');
    }
}

async function handleGenerate() {
    const generateBtn = document.getElementById('generateBtn');

    if (!generateBtn || generateBtn.disabled) {
        console.log('Generate button disabled or not found');
        return;
    }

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
        console.log('📋 Form data collected:', formData);

        let questions;
        try {
            // If textbook content provided, use the textbook endpoint
            if (formData.textbookContent && formData.textbookContent.length > 0) {
                console.log('📚 Using textbook endpoint:', `${API_BASE_URL}/api/generate_textbook`);
                const response = await fetch(`${API_BASE_URL}/api/generate_textbook`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(formData)
                });

                if (response.ok) {
                    const result = await response.json();
                    if (result.success) {
                        // Display only the model question paper
                        questions = result.modelQuestionPaper || '';
                        showNotification('✅ Model paper generated from textbook!', 'success');
                    } else {
                        throw new Error(result.error || 'Backend error');
                    }
                } else {
                    throw new Error(`HTTP ${response.status}`);
                }
            } else {
                console.log('📝 Using generate endpoint:', `${API_BASE_URL}/api/generate`);
                const response = await fetch(`${API_BASE_URL}/api/generate`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(formData)
                });

                if (response.ok) {
                    const result = await response.json();
                    if (result.success) {
                        questions = result.questions;
                        showNotification('✅ Questions generated successfully!', 'success');
                    } else {
                        throw new Error(result.error || 'Backend error');
                    }
                } else {
                    throw new Error(`HTTP ${response.status}`);
                }
            }
        } catch (backendError) {
            console.log('Backend failed, using demo mode:', backendError);
            questions = createDemoQuestions(formData);
            showNotification('⚠️ Using demo mode (backend unavailable)', 'warning');
        }

        displayResults(questions);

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
    const numQuestions = document.getElementById('numQuestions')?.value || 5;
    const syllabusText = document.getElementById('syllabusText')?.value || '';
    const sampleText = document.getElementById('sampleText')?.value || '';
    const textbookText = document.getElementById('textbookText')?.value || '';

    const difficulty = document.querySelector('input[name="difficulty"]:checked')?.value || 'easy';
    const questionTypes = Array.from(document.querySelectorAll('input[name="questionType"]:checked'))
        .map(cb => cb.value);

    return {
        numQuestions: parseInt(numQuestions),
        difficulty,
        questionTypes,
        syllabusContent: syllabusText.trim(),
        sampleContent: sampleText.trim()
        ,textbookContent: textbookText.trim()
    };
}

function createDemoQuestions(formData) {
    const { numQuestions, difficulty, questionTypes, syllabusContent, sampleContent } = formData;

    let questions = `🤖 AI GENERATED QUESTIONS (DEMO MODE)\n`;
    questions += `==========================================\n\n`;
    questions += `📊 Configuration:\n`;
    questions += `   • Questions: ${numQuestions}\n`;
    questions += `   • Difficulty: ${difficulty}\n`;
    questions += `   • Types: ${questionTypes.join(', ')}\n`;
    questions += `   • Syllabus Length: ${syllabusContent.length} characters\n`;
    questions += `   • Sample Content: ${sampleContent.length} characters\n\n`;

    const contentWords = syllabusContent.toLowerCase().split(/\s+/).filter(word => word.length > 3);
    const keyTerms = [...new Set(contentWords)].slice(0, 10);

    for (let i = 1; i <= numQuestions; i++) {
        const questionType = questionTypes[Math.floor(Math.random() * questionTypes.length)];

        if (questionType === 'mcq') {
            const term = keyTerms[Math.floor(Math.random() * keyTerms.length)] || 'concept';
            questions += `Question ${i}: [Multiple Choice - 2 marks]\n`;
            questions += `Which of the following best describes "${term}" in the context of the syllabus?\n\n`;
            questions += `A) A fundamental principle that governs the subject\n`;
            questions += `B) An advanced technique used in specialized applications ✓\n`;
            questions += `C) A deprecated method no longer in use\n`;
            questions += `D) A theoretical concept with no practical application\n\n`;
            questions += `Correct Answer: B\n\n`;
        } else if (questionType === 'short') {
            const term = keyTerms[Math.floor(Math.random() * keyTerms.length)] || 'key concepts';
            questions += `Question ${i}: [Short Answer - 5-7 marks]\n`;
            questions += `Explain the significance of "${term}" and provide examples from the syllabus content.\n\n`;
        } else if (questionType === 'long') {
            questions += `Question ${i}: [Long Answer - 10-15 marks]\n`;
            questions += `Critically analyze the main themes presented in the syllabus content. Discuss their interconnections and practical applications.\n\n`;
        }
    }

    if (sampleContent.length > 0) {
        questions += `\n📋 Note: Sample questions were provided (${sampleContent.length} characters) and used as reference.\n`;
    }

    questions += `\n📝 Note: This is demo mode. For AI-generated questions, ensure backend is running.\n`;
    questions += `⏰ Generated at: ${new Date().toLocaleString()}\n`;

    return questions;
}

function displayResults(questions) {
    const resultsContent = document.getElementById('resultsContent');
    const resultsSection = document.getElementById('resultsSection');

    if (resultsContent && resultsSection) {
        resultsContent.innerHTML = `<pre style="white-space: pre-wrap; font-family: inherit;">${questions}</pre>`;
        resultsSection.style.display = 'block';
        resultsSection.scrollIntoView({ behavior: 'smooth' });

        setupResultButtons();
        console.log('✅ Results displayed');
    }
}

function setupResultButtons() {
    const copyBtn = document.getElementById('copyBtn');
    const downloadBtn = document.getElementById('downloadBtn');
    const printBtn = document.getElementById('printBtn');

    if (copyBtn) {
        copyBtn.onclick = function () {
            const text = document.getElementById('resultsContent')?.textContent || '';
            navigator.clipboard.writeText(text).then(() => {
                showNotification('📋 Copied to clipboard!', 'success');
            });
        };
    }

    if (downloadBtn) {
        downloadBtn.onclick = function () {
            const text = document.getElementById('resultsContent')?.textContent || '';
            const blob = new Blob([text], { type: 'text/plain' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `questions_${new Date().getTime()}.txt`;
            a.click();
            URL.revokeObjectURL(url);
            showNotification('💾 Downloaded!', 'success');
        };
    }

    if (printBtn) {
        printBtn.onclick = function () {
            window.print();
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

        console.log('🔍 Checking backend at:', `${API_BASE_URL}/api/status`);
        const response = await fetch(`${API_BASE_URL}/api/status`);

        if (response.ok) {
            const data = await response.json();
            statusElement.className = 'status-indicator connected';

            let statusMessage = 'Backend online';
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
            throw new Error(`HTTP ${response.status}`);
        }
    } catch (error) {
        statusElement.className = 'status-indicator error';
        statusText.textContent = 'Backend offline (demo mode available)';
        console.log('⚠️ Backend offline, demo mode available:', error.message);
    }
}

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

// Tab switching
function switchTab(tabName) {
    console.log('🔄 Switching to tab:', tabName);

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

    console.log('✅ Tab switched to:', tabName);
}

// File upload functionality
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

    let infoId, uploadId;
    if (type === 'syllabus') {
        infoId = 'syllabusInfo'; uploadId = 'syllabusUpload';
    } else if (type === 'sample') {
        infoId = 'sampleInfo'; uploadId = 'sampleUpload';
    } else if (type === 'textbook') {
        infoId = 'textbookInfo'; uploadId = 'textbookUpload';
    } else {
        infoId = 'sampleInfo'; uploadId = 'sampleUpload';
    }
    showFileInfo(infoId, uploadId, file);

    showNotification('📄 Processing file...', 'info');

    try {
        if (file.name.toLowerCase().endsWith('.pdf')) {
            const formData = new FormData();
            formData.append('file', file);
            formData.append('type', type);

            console.log('📤 Uploading PDF to:', `${API_BASE_URL}/api/upload`);

            const response = await fetch(`${API_BASE_URL}/api/upload`, {
                method: 'POST',
                body: formData
            });

            console.log('📨 Response received:', response.status, response.statusText);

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
                const errorText = await response.text();
                console.error('❌ Upload error:', response.status, errorText);
                throw new Error(`HTTP ${response.status}: ${errorText || 'Failed to upload file'}`);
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

// File removal functions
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

