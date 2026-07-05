class AITimer {
    constructor(elementId, initialMinutes) {
        this.element = document.getElementById(elementId);
        this.totalSeconds = initialMinutes * 60;
        this.interval = null;
    }
    
    start() {
        if(this.interval) clearInterval(this.interval);
        this.updateDisplay();
        this.interval = setInterval(() => {
            this.totalSeconds--;
            if (this.totalSeconds <= 0) {
                this.totalSeconds = 0;
                clearInterval(this.interval);
                this.onComplete();
            }
            this.updateDisplay();
        }, 1000);
    }
    
    updateDisplay() {
        const hours = Math.floor(this.totalSeconds / 3600);
        const mins = Math.floor((this.totalSeconds % 3600) / 60);
        const secs = this.totalSeconds % 60;
        
        this.element.innerText = 
            `${hours.toString().padStart(2, '0')}:${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
        
        // Red pulse when under 5 minutes
        if (this.totalSeconds > 0 && this.totalSeconds <= 300) {
            this.element.classList.add('text-red-500');
        }
    }
    
    onComplete() {
        this.element.classList.remove('text-red-500');
        this.element.classList.add('text-red-600', 'animate-pulse');
        // Trigger Safety Guardian visualization
        if(typeof AgentVisualizer !== 'undefined') {
            AgentVisualizer.show(
                'SafetyGuardian', 
                'Screen time limit reached. Engaging device lock mode. Great job playing today!', 
                10000
            );
        }
    }
}
