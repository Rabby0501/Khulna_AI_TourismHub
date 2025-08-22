document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('wildlife-form');
    const fileInput = document.getElementById('wildlife-image');
    const preview = document.getElementById('preview');
    const previewImage = document.getElementById('preview-image');
    const resultDiv = document.getElementById('result');
    
    // Preview image when selected
    fileInput.addEventListener('change', function() {
        if (this.files && this.files[0]) {
            const reader = new FileReader();
            
            reader.onload = function(e) {
                preview.style.display = 'block';
                previewImage.src = e.target.result;
            }
            
            reader.readAsDataURL(this.files[0]);
        }
    });
    
    // Handle form submission
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        if (!fileInput.files[0]) {
            alert('Please select an image first');
            return;
        }
        
        // Show loading state
        resultDiv.innerHTML = `
            <div class="text-center">
                <div class="spinner-border text-success" role="status">
                    <span class="visually-hidden">Loading...</span>
                </div>
                <p class="mt-2">Identifying wildlife...</p>
            </div>
        `;
        
        const formData = new FormData();
        formData.append('file', fileInput.files[0]);
        
        try {
            const response = await fetch('/identify', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (data.error) {
                resultDiv.innerHTML = `
                    <div class="alert alert-danger">
                        ${data.error}
                    </div>
                `;
            } else {
                resultDiv.innerHTML = `
                    <div class="identification-result">
                        ${data.identification}
                        
                        <h5 class="mt-4">Safety Guidelines for Sundarbans</h5>
                        <ul class="safety-tips">
                            ${data.safety_tips.map(tip => `<li>${tip}</li>`).join('')}
                        </ul>
                    </div>
                `;
            }
        } catch (error) {
            resultDiv.innerHTML = `
                <div class="alert alert-danger">
                    Error identifying wildlife: ${error.message}
                </div>
            `;
        }
    });
});