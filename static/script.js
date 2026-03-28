document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('synthesis-form');
    const textInput = document.getElementById('text-input');
    const generateBtn = document.getElementById('generate-btn');
    const loader = document.querySelector('.loader');
    const btnText = document.querySelector('.btn-text');
    
    const resultsSection = document.getElementById('results-section');
    const resEmotion = document.getElementById('res-emotion');
    const resConfidence = document.getElementById('res-confidence');
    
    const resRate = document.getElementById('res-rate');
    const resPitch = document.getElementById('res-pitch');
    const resVolume = document.getElementById('res-volume');
    
    const audioOutput = document.getElementById('audio-output');
    const errorMessage = document.getElementById('error-message');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const text = textInput.value.trim();
        if (!text) return;
        
        // UI Loading state
        generateBtn.disabled = true;
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        resultsSection.classList.add('hidden');
        errorMessage.classList.add('hidden');
        
        // Background reset
        document.body.removeAttribute('data-emotion');
        
        const formData = new FormData();
        formData.append('text', text);
        
        try {
            const response = await fetch('/api/synthesize', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.error || 'Syntax failed');
            }
            
            // Set App Context
            document.body.setAttribute('data-emotion', data.emotion);
            
            // Fill Results UI
            resEmotion.textContent = data.emotion;
            resConfidence.textContent = (data.confidence * 100).toFixed(1) + '%';
            
            resRate.textContent = data.voice_parameters.rate;
            resPitch.textContent = data.voice_parameters.pitch;
            resVolume.textContent = data.voice_parameters.volume;
            
            // Set Audio
            audioOutput.src = data.audio_url + '?t=' + new Date().getTime(); // force reload if needed
            
            // Show Results
            resultsSection.classList.remove('hidden');
            
            // Play Audio Automatically
            audioOutput.play().catch(e => console.log('Auto-play prevented', e));
            
        } catch (error) {
            console.error('Error:', error);
            errorMessage.textContent = `An error occurred: ${error.message}`;
            errorMessage.classList.remove('hidden');
            resultsSection.classList.remove('hidden');
        } finally {
            // Restore UI
            generateBtn.disabled = false;
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
        }
    });
});
