/**
 * Rural Health Assistant JS Client
 * Handles chat stream, UI translations, dark mode, quick symptoms, copy buttons, and responsive sidebar.
 */

document.addEventListener('DOMContentLoaded', () => {
    // ----------------------------------------------------
    // STATE & CONFIG
    // ----------------------------------------------------
    let currentLang = localStorage.getItem('health_lang') || 'en';
    let chatState = null;
    let isDarkMode = localStorage.getItem('dark_mode') === 'true';

    // DOM Elements
    const chatFeed = document.getElementById('chat-feed');
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const clearChatBtn = document.getElementById('clear-chat-btn');
    const darkModeBtn = document.getElementById('dark-mode-btn');
    const langBtn = document.getElementById('lang-btn');
    const langDropdown = document.getElementById('lang-dropdown');
    const healthTipsBtn = document.getElementById('health-tips-btn');
    
    // Modal & Toast
    const tipModal = document.getElementById('tip-modal');
    const closeModalBtn = document.getElementById('close-modal-btn');
    const nextTipBtn = document.getElementById('next-tip-btn');
    const tipContent = document.getElementById('tip-content');
    const toast = document.getElementById('toast');

    // Sidebar
    const sidebar = document.getElementById('sidebar');
    const sidebarToggleBtn = document.getElementById('sidebar-toggle-btn');
    const menuIcon = sidebarToggleBtn.querySelector('.menu-icon');
    const closeIcon = sidebarToggleBtn.querySelector('.close-icon');

    // Translation Map
    const translations = {
        'en': {
            'app-title': 'Rural Health Assistant',
            'quick-symptoms': 'Quick Symptoms',
            'txt-fever': 'Fever',
            'txt-cold': 'Cold',
            'txt-cough': 'Cough',
            'txt-headache': 'Headache',
            'txt-stomach': 'Stomach Pain',
            'txt-vomiting': 'Vomiting',
            'txt-diarrhea': 'Diarrhea',
            'txt-allergy': 'Skin Allergy',
            'txt-weakness': 'Weakness',
            'txt-bodypain': 'Body Pain',
            'btn-health-tips': 'Daily Health Tips',
            'btn-clear-chat': 'Clear',
            'btn-dark-mode': 'Dark Mode',
            'btn-light-mode': 'Light Mode',
            'header-title': 'Rural Clinic Virtual Assistant',
            'header-subtitle': 'Chatbot-based virtual guidance for rural health support',
            'disclaimer-sidebar': 'This chatbot provides only basic health information and is not a substitute for professional medical advice.',
            'disclaimer-footer': '⚠️ Important: This chatbot provides only basic health guidance and must NEVER replace a professional doctor. In case of emergency, immediately seek professional clinical help.',
            'tip-modal-title': 'Daily Health Tip',
            'btn-next-tip': 'Get Another Tip',
            'input-placeholder': 'Type your symptoms here (e.g. fever, headache)...',
            'toast-copied': 'Response copied to clipboard!',
            'toast-clear': 'Chat history cleared.',
            'welcome-message': `Hello! I am your **Rural Health Assistant**.\n\nI can help you understand common symptoms and provide basic home guidance. Please select a symptom from the sidebar or type how you are feeling (e.g., 'I have fever' or 'cough').\n\n⚠️ *Disclaimer: I am an automated assistant and NOT a doctor. I cannot provide medical diagnosis.*`
        },
        'hi': {
            'app-title': 'ग्रामीण स्वास्थ्य सहायक',
            'quick-symptoms': 'त्वरित लक्षण',
            'txt-fever': 'बुखार',
            'txt-cold': 'सर्दी-जुकाम',
            'txt-cough': 'खांसी',
            'txt-headache': 'सिरदर्द',
            'txt-stomach': 'पेट दर्द',
            'txt-vomiting': 'उल्टी',
            'txt-diarrhea': 'दस्त',
            'txt-allergy': 'त्वचा एलर्जी',
            'txt-weakness': 'कमजोरी',
            'txt-bodypain': 'बदन दर्द',
            'btn-health-tips': 'दैनिक स्वास्थ्य सुझाव',
            'btn-clear-chat': 'साफ़ करें',
            'btn-dark-mode': 'डार्क मोड',
            'btn-light-mode': 'लाइट मोड',
            'header-title': 'ग्रामीण क्लिनिक वर्चुअल सहायक',
            'header-subtitle': 'ग्रामीण स्वास्थ्य सहायता के लिए चैटबॉट-आधारित वर्चुअल मार्गदर्शन',
            'disclaimer-sidebar': 'यह चैटबॉट केवल बुनियादी स्वास्थ्य जानकारी प्रदान करता है और पेशेवर चिकित्सा सलाह का विकल्प नहीं है।',
            'disclaimer-footer': '⚠️ महत्वपूर्ण: यह चैटबॉट केवल बुनियादी स्वास्थ्य मार्गदर्शन प्रदान करता है और इसे कभी भी पेशेवर डॉक्टर की जगह नहीं लेना चाहिए। आपातकालीन स्थिति में, तुरंत पेशेवर नैदानिक सहायता लें।',
            'tip-modal-title': 'दैनिक स्वास्थ्य सुझाव',
            'btn-next-tip': 'दूसरा सुझाव लें',
            'input-placeholder': 'अपने लक्षण यहाँ लिखें (जैसे बुखार, सिरदर्द)...',
            'toast-copied': 'प्रतिक्रिया क्लिपबोर्ड पर कॉपी की गई!',
            'toast-clear': 'चैट इतिहास साफ किया गया।',
            'welcome-message': `नमस्ते! मैं आपका **ग्रामीण स्वास्थ्य सहायक** हूँ।\n\nमैं आपको सामान्य लक्षणों को समझने और बुनियादी घरेलू सलाह प्रदान करने में मदद कर सकता हूँ। कृपया साइडबार से कोई लक्षण चुनें या लिखें कि आप कैसा महसूस कर रहे हैं (जैसे, 'मुझे बुखार है' या 'खांसी')।\n\n⚠️ *अस्वीकरण: मैं एक स्वचालित सहायक हूँ और डॉक्टर नहीं हूँ। मैं चिकित्सा निदान प्रदान नहीं कर सकता।*`
        },
        'hinglish': {
            'app-title': 'Rural Health Assistant',
            'quick-symptoms': 'Quick Symptoms',
            'txt-fever': 'Fever',
            'txt-cold': 'Cold',
            'txt-cough': 'Cough',
            'txt-headache': 'Headache',
            'txt-stomach': 'Stomach Pain',
            'txt-vomiting': 'Vomiting',
            'txt-diarrhea': 'Diarrhea',
            'txt-allergy': 'Skin Allergy',
            'txt-weakness': 'Weakness',
            'txt-bodypain': 'Body Pain',
            'btn-health-tips': 'Daily Health Tips',
            'btn-clear-chat': 'Clear',
            'btn-dark-mode': 'Dark Mode',
            'btn-light-mode': 'Light Mode',
            'header-title': 'Rural Clinic Virtual Assistant',
            'header-subtitle': 'Chatbot-based virtual guidance for rural health support',
            'disclaimer-sidebar': 'This chatbot provides only basic health information and is not a substitute for professional medical advice.',
            'disclaimer-footer': '⚠️ Important: This chatbot provides only basic health guidance and must NEVER replace a professional doctor. In case of emergency, immediately seek professional clinical help.',
            'tip-modal-title': 'Daily Health Tip',
            'btn-next-tip': 'Get Another Tip',
            'input-placeholder': 'Type your symptoms here (e.g. fever, headache)...',
            'toast-copied': 'Response copied to clipboard!',
            'toast-clear': 'Chat history cleared.',
            'welcome-message': `Hello! Main aapka **Rural Health Assistant** hoon.\n\nMain aapko aam bimariyon ke lakshano ko samajhne aur basic gharelu advice dene me madad kar sakta hoon. Kripya sidebar se koi lakshan chunein ya type karein ki aap kaisa mehsoos kar rahe hain (jaise, 'mujhe bukhar hai' ya 'cough').\n\n⚠️ *Disclaimer: Main ek automated assistant hoon aur doctor nahi hoon. Main medical diagnosis nahi de sakta.*`
        }
    };

    // ----------------------------------------------------
    // INITIALIZATION & UI
    // ----------------------------------------------------
    function init() {
        applyLanguage(true); // Don't trigger greeting append again
        applyTheme();
        appendGreeting();
    }

    // Language switcher
    function applyLanguage(isInit = false) {
        const trans = translations[currentLang];
        
        // Loop through all items that need dynamic translation key
        document.querySelectorAll('[data-key]').forEach(el => {
            const key = el.getAttribute('data-key');
            if (trans[key]) {
                // If it contains icons (SVG), preserve icon structure if it's an action/control btn
                if (el.tagName === 'SPAN' || el.classList.contains('logo-text') || el.classList.contains('control-label')) {
                    el.textContent = trans[key];
                } else {
                    // Try to preserve internal SVGs inside buttons/headers
                    const svg = el.querySelector('svg');
                    if (svg) {
                        const span = el.querySelector('span');
                        if (span) {
                            span.textContent = trans[key];
                        } else {
                            el.innerHTML = svg.outerHTML + ` <span>${trans[key]}</span>`;
                        }
                    } else {
                        el.innerHTML = trans[key];
                    }
                }
            }
        });

        // Set placeholders
        document.querySelectorAll('[data-placeholder-key]').forEach(el => {
            const key = el.getAttribute('data-placeholder-key');
            if (trans[key]) {
                el.placeholder = trans[key];
            }
        });

        // Update Theme Label
        updateThemeLabel();

        // Update language label in header dropdown btn
        let langLabel = 'English';
        if (currentLang === 'hi') langLabel = 'हिन्दी';
        else if (currentLang === 'hinglish') langLabel = 'Hinglish';
        document.getElementById('current-lang-label').textContent = langLabel;

        // Save selection
        localStorage.setItem('health_lang', currentLang);

        if (!isInit) {
            // Append a notice that language has been switched
            let switchNotice = '*Switched language to English*';
            if (currentLang === 'hi') switchNotice = '*भाषा को हिंदी में बदल दिया गया है*';
            else if (currentLang === 'hinglish') switchNotice = '*Language switched to Hinglish*';
            appendNotice(switchNotice);
        }
    }

    // Toggle Dropdown Display
    langBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        const isOpen = langDropdown.classList.contains('show');
        langBtn.setAttribute('aria-expanded', !isOpen);
        langDropdown.classList.toggle('show');
    });

    document.querySelectorAll('.lang-select-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            document.querySelectorAll('.lang-select-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            currentLang = btn.getAttribute('data-lang');
            applyLanguage(false);
            langDropdown.classList.remove('show');
            langBtn.setAttribute('aria-expanded', 'false');
        });
    });

    // Close language dropdown if clicking outside
    document.addEventListener('click', () => {
        langDropdown.classList.remove('show');
        langBtn.setAttribute('aria-expanded', 'false');
    });

    // Theme (Dark / Light Mode)
    function applyTheme() {
        const sunIcon = darkModeBtn.querySelector('.sun-icon');
        const moonIcon = darkModeBtn.querySelector('.moon-icon');

        if (isDarkMode) {
            document.body.classList.add('dark-mode');
            document.body.classList.remove('light-mode');
            sunIcon.classList.remove('hidden');
            moonIcon.classList.add('hidden');
        } else {
            document.body.classList.add('light-mode');
            document.body.classList.remove('dark-mode');
            sunIcon.classList.add('hidden');
            moonIcon.classList.remove('hidden');
        }
        updateThemeLabel();
        localStorage.setItem('dark_mode', isDarkMode);
    }

    function updateThemeLabel() {
        const themeLabel = document.getElementById('theme-label');
        if (themeLabel) {
            themeLabel.textContent = isDarkMode ? 
                translations[currentLang]['btn-light-mode'] : 
                translations[currentLang]['btn-dark-mode'];
        }
    }

    darkModeBtn.addEventListener('click', () => {
        isDarkMode = !isDarkMode;
        applyTheme();
    });

    // ----------------------------------------------------
    // MARKDOWN PARSER (Offline Client-side)
    // ----------------------------------------------------
    function parseMarkdown(text) {
        if (!text) return "";
        
        let lines = text.split('\n');
        let formattedLines = [];
        let inList = false;
        let listType = null; // 'ul' or 'ol'
        
        for (let line of lines) {
            let trimmed = line.trim();
            
            // 1. Headers (### Header)
            if (trimmed.startsWith('### ')) {
                if (inList) {
                    formattedLines.push(listType === 'ul' ? '</ul>' : '</ol>');
                    inList = false;
                    listType = null;
                }
                formattedLines.push(`<h3>${trimmed.substring(4)}</h3>`);
                continue;
            }
            
            // 2. Bullet list item starting with "- " or "* "
            let bulletMatch = trimmed.match(/^[-*]\s+(.*)$/);
            if (bulletMatch) {
                if (!inList || listType !== 'ul') {
                    if (inList) formattedLines.push(listType === 'ul' ? '</ul>' : '</ol>');
                    formattedLines.push('<ul>');
                    inList = true;
                    listType = 'ul';
                }
                let content = parseInlineMarkdown(bulletMatch[1]);
                formattedLines.push(`<li>${content}</li>`);
                continue;
            }
            
            // 3. Numbered list item starting with "1. " or "2. "
            let numMatch = trimmed.match(/^\d+\.\s+(.*)$/);
            if (numMatch) {
                if (!inList || listType !== 'ol') {
                    if (inList) formattedLines.push(listType === 'ul' ? '</ul>' : '</ol>');
                    formattedLines.push('<ol>');
                    inList = true;
                    listType = 'ol';
                }
                let content = parseInlineMarkdown(numMatch[1]);
                formattedLines.push(`<li>${content}</li>`);
                continue;
            }
            
            // Close list if we reach an empty line or non-list line
            if (inList && trimmed === "") {
                formattedLines.push(listType === 'ul' ? '</ul>' : '</ol>');
                inList = false;
                listType = null;
            }
            
            // 4. Regular paragraph
            if (trimmed !== "") {
                let content = parseInlineMarkdown(trimmed);
                formattedLines.push(`<p>${content}</p>`);
            } else {
                formattedLines.push('');
            }
        }
        
        if (inList) {
            formattedLines.push(listType === 'ul' ? '</ul>' : '</ol>');
        }
        
        return formattedLines.join('\n');
    }

    function parseInlineMarkdown(text) {
        let result = text;
        // Bold: **text**
        result = result.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        // Italics: *text*
        result = result.replace(/\*(.*?)\*/g, '<em>$1</em>');
        return result;
    }

    // ----------------------------------------------------
    // CHAT ACTIONS
    // ----------------------------------------------------
    function getCurrentTime() {
        const now = new Date();
        let hours = now.getHours();
        let minutes = now.getMinutes();
        const ampm = hours >= 12 ? 'PM' : 'AM';
        hours = hours % 12;
        hours = hours ? hours : 12; // the hour '0' should be '12'
        minutes = minutes < 10 ? '0' + minutes : minutes;
        return `${hours}:${minutes} ${ampm}`;
    }

    function appendMessage(sender, text, isEmergency = false, time = null) {
        const messageTime = time || getCurrentTime();
        
        const row = document.createElement('div');
        row.className = `message-row ${sender}-row`;
        
        const bubble = document.createElement('div');
        bubble.className = 'message-bubble';
        if (isEmergency) {
            bubble.classList.add('emergency-card');
        }

        // Parse markdown text to html
        const parsedContent = parseMarkdown(text);
        bubble.innerHTML = parsedContent;
        
        // Add timestamp
        const timeSpan = document.createElement('span');
        timeSpan.className = 'message-time';
        timeSpan.textContent = messageTime;
        bubble.appendChild(timeSpan);

        // Add copy button to bot messages
        if (sender === 'bot' && !isEmergency) {
            const copyBtn = document.createElement('button');
            copyBtn.className = 'copy-btn';
            copyBtn.title = 'Copy Response';
            copyBtn.innerHTML = `
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="copy-icon"><rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="check-icon hidden"><polyline points="20 6 9 17 4 12"></polyline></svg>
            `;
            copyBtn.addEventListener('click', (e) => {
                e.stopPropagation();
                copyToClipboard(text, copyBtn);
            });
            bubble.appendChild(copyBtn);
        }

        row.appendChild(bubble);
        chatFeed.appendChild(row);
        
        autoScroll();
    }

    function appendGreeting() {
        const welcome = translations[currentLang]['welcome-message'];
        appendMessage('bot', welcome);
    }

    function appendNotice(text) {
        const row = document.createElement('div');
        row.className = 'message-row bot-row';
        const bubble = document.createElement('div');
        bubble.className = 'message-bubble';
        bubble.style.border = 'none';
        bubble.style.background = 'transparent';
        bubble.style.boxShadow = 'none';
        bubble.style.fontSize = '0.8rem';
        bubble.style.color = 'var(--text-muted)';
        bubble.style.padding = '0.2rem 1rem';
        bubble.innerHTML = parseMarkdown(text);
        row.appendChild(bubble);
        chatFeed.appendChild(row);
        autoScroll();
    }

    function showTypingIndicator() {
        const row = document.createElement('div');
        row.className = 'message-row bot-row';
        row.id = 'typing-indicator-row';
        
        const bubble = document.createElement('div');
        bubble.className = 'message-bubble typing-indicator';
        
        bubble.innerHTML = '<span></span><span></span><span></span>';
        
        row.appendChild(bubble);
        chatFeed.appendChild(row);
        autoScroll();
    }

    function removeTypingIndicator() {
        const indicator = document.getElementById('typing-indicator-row');
        if (indicator) {
            indicator.remove();
        }
    }

    function autoScroll() {
        chatFeed.scrollTo({
            top: chatFeed.scrollHeight,
            behavior: 'smooth'
        });
    }

    // Copy clip action
    function copyToClipboard(text, buttonElement) {
        navigator.clipboard.writeText(text).then(() => {
            const copyIcon = buttonElement.querySelector('.copy-icon');
            const checkIcon = buttonElement.querySelector('.check-icon');
            
            copyIcon.classList.add('hidden');
            checkIcon.classList.remove('hidden');
            
            showToast(translations[currentLang]['toast-copied']);
            
            setTimeout(() => {
                copyIcon.classList.remove('hidden');
                checkIcon.classList.add('hidden');
            }, 2000);
        }).catch(err => {
            console.error('Failed to copy: ', err);
        });
    }

    function showToast(message) {
        toast.textContent = message;
        toast.classList.remove('hidden');
        // Restart animation
        toast.style.animation = 'none';
        toast.offsetHeight; // trigger reflow
        toast.style.animation = null;
        
        setTimeout(() => {
            toast.classList.add('hidden');
        }, 2300);
    }

    // Send Message
    async function sendMessage(text) {
        if (!text) return;
        
        // Append user message
        appendMessage('user', text);
        
        // Show typing animation
        showTypingIndicator();
        
        // Call backend API
        try {
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    message: text,
                    lang: currentLang,
                    state: chatState
                })
            });

            removeTypingIndicator();

            if (!response.ok) {
                throw new Error('API server returned error status');
            }

            const data = await response.json();
            
            // Save state for rule tracking
            chatState = data.state;
            
            // Auto-detect language update from server response
            if (data.lang && data.lang !== currentLang) {
                currentLang = data.lang;
                applyLanguage(true); // silent update, no duplicate notices
                // Update dropdown active class
                document.querySelectorAll('.lang-select-btn').forEach(b => {
                    if (b.getAttribute('data-lang') === currentLang) {
                        b.classList.add('active');
                    } else {
                        b.classList.remove('active');
                    }
                });
            }
            
            // Append bot response
            appendMessage('bot', data.message, data.emergency);

        } catch (error) {
            console.error('Error sending message:', error);
            removeTypingIndicator();
            const errMsg = currentLang === 'en' ? 
                "⚠️ Sorry, I ran into an issue connecting to the assistant. Please make sure the Flask server is running." :
                "⚠️ क्षमा करें, सहायक से कनेक्ट करने में कोई समस्या हुई। कृपया सुनिश्चित करें कि फ़्लास्क सर्वर चल रहा है।";
            appendMessage('bot', errMsg);
        }
    }

    // Form submission
    chatForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const text = userInput.value.trim();
        if (text) {
            sendMessage(text);
            userInput.value = '';
        }
    });

    // Quick Symptoms Handler
    document.querySelectorAll('.symptom-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            // Get value from data-symptom
            const symptomValue = btn.getAttribute('data-symptom');
            
            // Translate symptom button label to string in current language to display in user bubble
            const key = btn.getAttribute('data-key');
            const langText = translations[currentLang][key.replace('symptom-', 'txt-')];
            
            // Send the English-mapped symptom word to backend for logic trigger,
            // but we can just send the direct text string the user sees. The backend is 
            // mapped to trigger on both English and Hindi symptoms!
            sendMessage(langText || symptomValue);
            
            // Close mobile sidebar after symptom click
            if (sidebar.classList.contains('open')) {
                toggleMobileSidebar();
            }
        });
    });

    // Clear Chat Handler
    clearChatBtn.addEventListener('click', () => {
        chatFeed.innerHTML = '';
        chatState = null;
        appendGreeting();
        showToast(translations[currentLang]['toast-clear']);
    });

    // ----------------------------------------------------
    // DAILY HEALTH TIPS MODAL
    // ----------------------------------------------------
    async function fetchHealthTip() {
        tipContent.textContent = currentLang === 'en' ? "Loading daily health tip..." : "दैनिक स्वास्थ्य सुझाव लोड हो रहा है...";
        try {
            const response = await fetch(`/api/tips?lang=${currentLang}`);
            if (!response.ok) throw new Error('Failed to fetch tip');
            const data = await response.json();
            tipContent.textContent = data.tip;
        } catch (error) {
            console.error('Error fetching health tip:', error);
            tipContent.textContent = currentLang === 'en' ? 
                "Drink clean water and wash hands before meals." : 
                "साफ पानी पिएं और भोजन से पहले हाथ धोएं।";
        }
    }

    healthTipsBtn.addEventListener('click', () => {
        fetchHealthTip();
        tipModal.classList.remove('hidden');
    });

    closeModalBtn.addEventListener('click', () => {
        tipModal.classList.add('hidden');
    });

    // Click outside modal card to close
    tipModal.addEventListener('click', (e) => {
        if (e.target === tipModal) {
            tipModal.classList.add('hidden');
        }
    });

    nextTipBtn.addEventListener('click', () => {
        fetchHealthTip();
    });

    // ----------------------------------------------------
    // RESPONSIVE SIDEBAR MOBILE
    // ----------------------------------------------------
    function toggleMobileSidebar() {
        const isOpen = sidebar.classList.contains('open');
        if (isOpen) {
            sidebar.classList.remove('open');
            menuIcon.classList.remove('hidden');
            closeIcon.classList.add('hidden');
        } else {
            sidebar.classList.add('open');
            menuIcon.classList.add('hidden');
            closeIcon.classList.remove('hidden');
        }
    }

    sidebarToggleBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        toggleMobileSidebar();
    });

    // Close mobile sidebar if clicking on main body
    chatFeed.addEventListener('click', () => {
        if (sidebar.classList.contains('open')) {
            toggleMobileSidebar();
        }
    });

    // Close modal on escape key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            tipModal.classList.add('hidden');
            langDropdown.classList.remove('show');
            langBtn.setAttribute('aria-expanded', 'false');
            if (sidebar.classList.contains('open')) {
                toggleMobileSidebar();
            }
        }
    });

    // ----------------------------------------------------
    // INITIATION
    // ----------------------------------------------------
    init();
});
