document.addEventListener('DOMContentLoaded', () => {
    const textInput = document.getElementById('textInput');
    const generateBtn = document.getElementById('generateBtn');
    const btnText = document.querySelector('.btn-text');
    const loader = document.querySelector('.loader');
    const resultBox = document.getElementById('resultBox');
    const emotionBadge = document.getElementById('emotionBadge');
    const intensityBadge = document.getElementById('intensityBadge');
    const audioPlayer = document.getElementById('audioPlayer');

    generateBtn.addEventListener('click', async () => {
        const text = textInput.value.trim();
        if (!text) {
            alert('Please enter some text first.');
            return;
        }

        // Setup loading state
        generateBtn.disabled = true;
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        resultBox.classList.add('hidden');
        audioPlayer.classList.add('hidden');
        
        try {
            const response = await fetch('/api/synthesize', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ text: text })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.detail || 'Failed to synthesize speech');
            }

            // Update UI with results
            emotionBadge.textContent = data.emotion;
            
            // Map the colors dynamically based on emotion
            const colors = {
                joy: 'rgba(16, 185, 129, 0.2)',
                sadness: 'rgba(59, 130, 246, 0.2)',
                anger: 'rgba(239, 68, 68, 0.2)',
                fear: 'rgba(245, 158, 11, 0.2)',
                surprise: 'rgba(236, 72, 153, 0.2)',
                neutral: 'rgba(107, 114, 128, 0.2)',
                disgust: 'rgba(139, 92, 246, 0.2)'
            };
            const textColors = {
                joy: '#6ee7b7',
                sadness: '#93c5fd',
                anger: '#fca5a5',
                fear: '#fcd34d',
                surprise: '#f472b6',
                neutral: '#d1d5db',
                disgust: '#c4b5fd'
            };

            const bg = colors[data.emotion.toLowerCase()] || colors.neutral;
            const tc = textColors[data.emotion.toLowerCase()] || textColors.neutral;
            
            emotionBadge.style.backgroundColor = bg;
            emotionBadge.style.color = tc;
            emotionBadge.style.borderColor = bg.replace('0.2', '0.4');

            intensityBadge.textContent = `${Math.round(data.intensity * 100)}%`;

            resultBox.classList.remove('hidden');

            // Load audio
            audioPlayer.src = data.audio_url + '?t=' + new Date().getTime(); // Prevent caching
            audioPlayer.classList.remove('hidden');
            audioPlayer.play();

        } catch (error) {
            alert("Error: " + error.message);
        } finally {
            // Restore button state
            generateBtn.disabled = false;
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
        }
    });

    // Handle enter key to submit
    textInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            generateBtn.click();
        }
    });
});
