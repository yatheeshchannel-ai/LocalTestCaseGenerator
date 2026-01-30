document.addEventListener('DOMContentLoaded', () => {

    // DOM Elements
    const inputText = document.getElementById('input-text');
    const generateBtn = document.getElementById('generate-btn');
    const clearBtn = document.getElementById('clear-btn');
    const outputPanel = document.getElementById('output-panel');
    const resultCode = document.getElementById('result-code');
    const copyBtn = document.getElementById('copy-btn');
    const modelSelect = document.getElementById('model-select');
    const loader = document.querySelector('.loader-spinner');
    const btnText = document.querySelector('.btn-text');

    // API Endpoint
    const API_URL = 'http://localhost:5000/generate';

    // Model Config
    // const MODEL_NAME = 'llama3.2:3b'; // Removed constant, using dropdown now

    // State
    let isGenerating = false;

    // Functions
    async function handleGenerate() {
        const text = inputText.value.trim();

        if (!text) {
            alert("Please enter some input first.");
            return;
        }

        if (isGenerating) return;

        // Set Loading State
        setLoading(true);
        outputPanel.classList.add('hidden'); // Blur it initially
        resultCode.textContent = "";

        try {
            const response = await fetch(API_URL, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    input_text: text,
                    model: modelSelect.value // Use selected value
                })
            });

            const data = await response.json();

            if (data.success) {
                // Remove Markdown code block ticks if present
                let cleanCode = data.test_cases.replace(/^```[a-z]*\n/i, '').replace(/```$/, '');

                resultCode.textContent = cleanCode;

                // Apply syntax highlighting
                hljs.highlightElement(resultCode);

                // Show Result
                outputPanel.classList.remove('hidden');

                // Scroll to result on mobile
                if (window.innerWidth <= 768) {
                    outputPanel.scrollIntoView({ behavior: 'smooth' });
                }
            } else {
                alert(`Error: ${data.error || 'Unknown error occurred'}`);
            }

        } catch (error) {
            console.error('Fetch error:', error);
            alert("Could not connect to the backend. Is the Flask server running?");
        } finally {
            setLoading(false);
        }
    }

    function setLoading(loading) {
        isGenerating = loading;
        if (loading) {
            btnText.classList.add('hidden');
            loader.classList.remove('hidden');
            generateBtn.style.cursor = 'wait';
            inputText.disabled = true;
        } else {
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
            generateBtn.style.cursor = 'pointer';
            inputText.disabled = false;
        }
    }

    function handleClear() {
        inputText.value = '';
        outputPanel.classList.add('hidden');
        inputText.focus();
    }

    function handleCopy() {
        const code = resultCode.textContent;
        navigator.clipboard.writeText(code).then(() => {
            const originalIcon = copyBtn.innerHTML;
            copyBtn.innerHTML = `<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 6L9 17l-5-5"></path></svg>`;
            setTimeout(() => {
                copyBtn.innerHTML = originalIcon;
            }, 2000);
        });
    }

    // Event Listeners
    generateBtn.addEventListener('click', handleGenerate);
    clearBtn.addEventListener('click', handleClear);
    copyBtn.addEventListener('click', handleCopy);

    // Initial highlight init (unlikely needed empty but good practice)
    hljs.highlightAll();
});
